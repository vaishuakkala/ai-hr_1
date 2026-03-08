from openai import OpenAI
import os

# Create OpenAI client (uses environment variable for security)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def rank_candidates(job_description, candidates):
    """
    Rank multiple candidates against the job description.
    candidates = list of resume texts
    """

    # Combine all candidates into one string
    candidate_text = ""

    for i, candidate in enumerate(candidates):
        candidate_text += f"\nCandidate {i+1}:\n{candidate}\n"

    prompt = f"""
You are an expert HR recruiter.

Job Description:
{job_description}

Candidates:
{candidate_text}

Evaluate all candidates and rank them from BEST to WORST.

For each candidate provide:
1. Rank
2. Candidate Name (if available)
3. Score out of 100
4. Short reason why they match the job

Return a ranked list.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def hr_chat(job_description, candidates, question):
    """
    HR assistant chat for recruiter questions
    """

    candidate_text = ""

    for i, candidate in enumerate(candidates):
        candidate_text += f"\nCandidate {i+1}:\n{candidate}\n"

    prompt = f"""
You are an AI HR assistant.

Job Description:
{job_description}

Candidates:
{candidate_text}

HR Question:
{question}

Answer clearly and help the recruiter understand the candidates.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content