import re

SKILLS = [
    "python", "sql", "machine learning", "deep learning", "nlp", "pandas",
    "numpy", "tensorflow", "pytorch", "langchain", "rag", "openai",
]


def extract_skills(text):
    """Return skills that appear as whole words (so 'storage' is not 'rag')."""
    text = " ".join(text.lower().split())
    return [
        skill for skill in SKILLS
        if re.search(rf"(?<![a-z0-9]){re.escape(skill)}(?![a-z0-9])", text)
    ]
