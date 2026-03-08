from googleapiclient.discovery import build
from datetime import datetime

def create_interview_event(service, candidate_email, interview_time):

    event = {
        "summary": "HireGenie Interview",
        "description": "Technical Interview",
        "start": {
            "dateTime": interview_time,
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": interview_time,
            "timeZone": "Asia/Kolkata",
        },
        "attendees": [
            {"email": candidate_email}
        ],
    }

    event = service.events().insert(
        calendarId="primary",
        body=event
    ).execute()

    return event["htmlLink"]