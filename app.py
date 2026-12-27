import os
import tempfile

import streamlit as st

from evaluator import evaluate_answer
from rag import create_vector_store, generate_question
from resume_parser import extract_resume_text
from skill_extractor import extract_skills

st.set_page_config(page_title="InterviewGPT", page_icon="🤖", layout="wide")
st.title("🤖 InterviewGPT")
st.subheader("AI Interview Coach using RAG + Groq")


def with_temp_pdf(uploaded, func):
    """Save the upload to a temp file, process it, then delete it."""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded.getvalue())
    try:
        return func(tmp.name)
    finally:
        os.remove(tmp.name)


st.header("📄 Upload Resume")
resume = st.file_uploader("Upload Resume PDF", type=["pdf"])
skills = []

if resume:
    text = with_temp_pdf(resume, extract_resume_text)
    st.subheader("Resume Preview")
    st.write(text[:1000])
    skills = extract_skills(text)
    st.subheader("Detected Skills")
    if skills:
        st.write(", ".join(skills))
    else:
        st.warning("No skills detected.")

st.header("📚 Upload Interview Questions PDF")
pdf = st.file_uploader("Upload Interview Questions PDF", type=["pdf"])

if pdf and st.button("Generate Interview Question"):
    try:
        with st.spinner("Generating question..."):
            # Build the index only when a different PDF is uploaded
            if st.session_state.get("pdf_id") != pdf.file_id:
                st.session_state.vectordb = with_temp_pdf(pdf, create_vector_store)
                st.session_state.pdf_id = pdf.file_id
                st.session_state.asked = []
            question, context = generate_question(
                st.session_state.vectordb, skills, st.session_state.asked
            )
        st.session_state.question = question
        st.session_state.context = context
        st.session_state.asked.append(question)
        st.session_state.answer = ""
        st.session_state.pop("feedback", None)
    except Exception as e:
        st.error(str(e))

if "question" in st.session_state:
    st.header("🎤 Interview Question")
    st.info(st.session_state.question)
    answer = st.text_area("Enter Your Answer", height=200, key="answer")

    if st.button("Evaluate Answer"):
        if not answer.strip():
            st.warning("Please enter an answer.")
        else:
            try:
                with st.spinner("Evaluating..."):
                    st.session_state.feedback = evaluate_answer(
                        st.session_state.question, answer, st.session_state.context
                    )
            except Exception as e:
                st.error(str(e))

    if "feedback" in st.session_state:
        st.header("📊 Interview Evaluation")
        st.markdown(st.session_state.feedback)

st.caption("InterviewGPT | Resume Analysis | RAG | Groq")
