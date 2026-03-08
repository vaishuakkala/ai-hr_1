import smtplib
from email.mime.text import MIMEText

def send_interview_email(candidate_email, candidate_name, interview_time):

    sender_email = "vaishuakkala466@gmail.com"
    sender_password = "Vaishu@466"

    subject = "Interview Shortlisting - HireGenie"

    body = f"""
Dear {candidate_name},

Congratulations! You have been shortlisted for the next round.

Interview Time: {interview_time}

Please confirm your availability.

Best Regards,
HR Team
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = candidate_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, sender_password)
        server.send_message(msg)