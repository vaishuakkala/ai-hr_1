import streamlit as st
from resume_parser import extract_text
from ai_agent import rank_candidates, hr_chat
from email_sender import send_interview_email
if "candidates" not in st.session_state:
    st.session_state.candidates = []

st.title("HireGenie - AI HR Automation Agent")

st.write("Upload resumes and let AI analyze candidates")

# Job description input
job_description = st.text_area("Enter Job Description")

# Upload resumes
uploaded_files = st.file_uploader(
    "Upload Resumes",
    type=["pdf"],
    accept_multiple_files=True
)

# Analyze button
if st.button("Analyze Candidates"):

    if not job_description:
        st.warning("Please enter a job description")

    elif not uploaded_files:
        st.warning("Please upload resumes")

    else:
        st.session_state.candidates = []

        for file in uploaded_files:
            text = extract_text(file)
            st.session_state.candidates.append(text)

        st.subheader("Candidate Analysis")

        result = rank_candidates(job_description, st.session_state.candidates)

        st.write(result)
      # Shortlist candidates
if len(st.session_state.candidates) > 0:

    st.subheader("Shortlist Candidates")

    num_shortlist = st.number_input(
        "How many candidates to shortlist?",
        min_value=1,
        max_value=len(st.session_state.candidates),
        value=min(3, len(st.session_state.candidates))
    )

    shortlisted = st.session_state.candidates[:num_shortlist]

    for candidate in shortlisted:
        st.write(candidate)

    st.subheader("Schedule Interview")

interview_time = st.datetime_input("Select Interview Time")

candidate_email = st.text_input("Candidate Email")

if st.button("Schedule Interview"):

    send_interview_email(
        candidate_email,
        "Candidate",
        interview_time
    )

    st.success("Interview email sent!")
    

    #    HR AI assistant
    
st.subheader("HR AI Assistant")


question = st.text_input("Ask something about the candidates")

if st.button("Ask AI"):

    if question.strip() == "":
        st.warning("Please enter a question")

    elif len(st.session_state.candidates) == 0:
        st.warning("Please analyze candidates first")

    else:
        answer = hr_chat(job_description, st.session_state.candidates, question)
        st.write(answer)
