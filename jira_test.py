import os
import requests
from dotenv import load_dotenv

load_dotenv()

url = f"{os.environ['JIRA_BASE_URL']}/rest/api/3/issue"
auth = (os.environ["JIRA_EMAIL"], os.environ["JIRA_API_TOKEN"])

payload = {
    "fields": {
        "project": {"key": os.environ["JIRA_PROJECT_KEY"]},
        "summary": "Test ticket created from Python",
        "issuetype": {"name": "Task"},
    }
}

response = requests.post(url, json=payload, auth=auth)
print("Status:", response.status_code)
print(response.json())