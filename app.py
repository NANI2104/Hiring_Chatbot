import streamlit as st
import os

# Debugging info (can be removed later)
print("Current working directory:", os.getcwd())
print("Files in folder:", os.listdir(os.getcwd()))

# Greeting and Consent
GREETING = "👋 Welcome to TalentScout! I'll guide you through a quick screening."
CONSENT_TEXT = "I agree to provide my information for screening purposes."

from utils import (
    validate_email, validate_phone, parse_tech_stack,
    generate_questions, store_candidate_data, reset_state
)

# Initialize session state
if "step" not in st.session_state:
    reset_state()

if "answers" not in st.session_state:
    st.session_state["answers"] = []

st.title("TalentScout - Hiring Assistant")
st.write(GREETING)

# Consent checkbox
consent = st.checkbox(CONSENT_TEXT)
if not consent:
    st.warning("You need to agree to the terms to proceed.")
    st.stop()

# Collect basic info
if st.session_state["step"] == "info":
    st.header("Candidate Information")
    full_name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    experience = st.number_input("Years of Experience", min_value=0, max_value=50, step=1)
    desired_position = st.text_input("Desired Position(s)")
    location = st.text_input("Current Location")

    if st.button("Next"):
        if not validate_email(email):
            st.error("Invalid email format.")
        elif not validate_phone(phone):
            st.error("Invalid phone number.")
        else:
            st.session_state.update({
                "full_name": full_name,
                "email": email,
                "phone": phone,
                "experience": experience,
                "desired_position": desired_position,
                "location": location,
                "step": "tech"
            })
            st.rerun()

# Collect tech stack
elif st.session_state["step"] == "tech":
    st.header("Technical Skills")
    tech_input = st.text_area("Enter your tech stack (comma-separated)")
    if st.button("Generate Questions"):
        st.session_state["tech_stack"] = parse_tech_stack(tech_input)
        st.session_state["questions"] = generate_questions(st.session_state["tech_stack"])
        st.session_state["answers"] = [""] * len(st.session_state["questions"])  # Initialize empty answers
        st.session_state["step"] = "questions"
        st.rerun()

# Ask technical questions with multiple-choice answers
elif st.session_state["step"] == "questions":
    st.header("Technical Interview Questions")

    options = ["Beginner", "Intermediate", "Advanced", "Expert"]

    for i, q in enumerate(st.session_state["questions"]):
        st.session_state["answers"][i] = st.radio(
            f"{q}",
            options,
            index=options.index(st.session_state["answers"][i]) if st.session_state["answers"][i] in options else 0,
            key=f"q_{i}"
        )

    if st.button("Finish"):
        st.session_state["step"] = "conclude"
        st.rerun()

# Conclude step
elif st.session_state["step"] == "conclude":
    st.success("Thanks! Your answers were submitted successfully. 🙌")

    # Persist everything
    store_candidate_data(st.session_state)
    st.write("We’ll review your information and reach out with next steps. You can close this tab now.")

    # Show a summary
    with st.expander("View the answers you submitted"):
        for i, (q, a) in enumerate(zip(st.session_state["questions"], st.session_state.get("answers", []))):
            st.markdown(f"**Q{i+1}. {q}**")
            st.write(a)

    # Reset button for a new candidate
    if st.button("Start a new screening"):
        reset_state()
        st.rerun()
