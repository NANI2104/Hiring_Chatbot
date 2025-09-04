import re
import streamlit as st

def validate_email(email: str) -> bool:
    """Check if email format is valid"""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def validate_phone(phone: str) -> bool:
    """Check if phone number has only digits and 10–15 characters"""
    pattern = r'^\+?\d{10,15}$'
    return re.match(pattern, phone) is not None

def parse_tech_stack(tech_input: str):
    """Split comma-separated tech stack into a list"""
    return [t.strip() for t in tech_input.split(",") if t.strip()]

def generate_questions(tech_stack):
    """Generate mock interview questions for each technology"""
    questions = []
    for tech in tech_stack:
        questions.append(f"What is {tech} and how have you used it?")
        questions.append(f"What are the key challenges when working with {tech}?")
    return questions

def store_candidate_data(session_state):
    """Write candidate data to a JSON file (demo storage)."""
    import json, os
    DATA_FILE = "candidate_data.json"

    record = {
        "full_name": session_state.get("full_name", ""),
        "email": session_state.get("email", ""),
        "phone": session_state.get("phone", ""),
        "experience": session_state.get("experience", 0),
        "desired_position": session_state.get("desired_position", ""),
        "location": session_state.get("location", ""),
        "tech_stack": session_state.get("tech_stack", []),
        "questions": session_state.get("questions", []),
        "answers": session_state.get("answers", []),
    }

    data = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []

    data.append(record)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def reset_state():
    """Reset Streamlit session state"""
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state['step'] = 'info'
def generate_questions(tech_stack):
    questions = []
    for tech in tech_stack:
        if tech.lower() == "python":
            questions.append("What are Python decorators and how do you use them?")
            questions.append("Explain Python's Global Interpreter Lock (GIL).")
        elif tech.lower() == "django":
            questions.append("What is the difference between a Django model and a form?")
            questions.append("How does Django handle database migrations?")
        elif tech.lower() == "react":
            questions.append("What are React hooks and why are they used?")
        # Add more tech mappings...
        else:
            questions.append(f"What is your level of experience with {tech}?")
    return questions[:5]  # limit to 3–5
