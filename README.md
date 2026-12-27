# InterviewGPT

**AI interview coach using Retrieval-Augmented Generation (RAG).**

Upload a resume and an interview-question PDF. InterviewGPT extracts your skills, retrieves relevant reference material, asks skill-focused questions and gives feedback on your answers.

## Features

- Extracts candidate skills from a resume PDF
- Chunks the reference PDF and indexes embeddings in a Chroma vector database
- Retrieves relevant passages to generate skill-focused interview questions
- Evaluates each answer with a score, strengths, weaknesses, missing concepts and an improved answer

## How it works

```
Resume PDF + Question PDF
        ↓
Extract skills · Chunk text · Create embeddings
        ↓
Chroma vector database
        ↓
Retrieve relevant passages → LLM (Groq) generates questions
        ↓
Candidate answers → LLM evaluates → Feedback
```

## Tech stack

Python · Streamlit · LangChain · Chroma · Hugging Face embeddings · Groq API

## Run locally

'''bash
git clone https://github.com/Pasalapudi-Greeshmasri/InterviewGPT.git
cd InterviewGPT
pip install -r requirements.txt
```

Create a `.env` file in the project folder:

```
GROQ_API_KEY=your_key_here
```

Then start the app:

```bash
streamlit run app.py
```

Never commit your API key. Keep it in the `.env` file, which is listed in `.gitignore`.

## Screenshots

Screenshots of the app will be added here.

## Built during

Gen AI with Prompt Engineering internship, Datavalley India Pvt. Ltd. (in collaboration with APSCHE), 2026.

## Author

Greeshma Sri Pasalapudi

- LinkedIn: [Greeshma Sri Pasalapudi](https://www.linkedin.com/in/pasalapudi-greeshmasri)
- GitHub: [Pasalapudi-Greeshmasri](https://github.com/Pasalapudi-Greeshmasri)
