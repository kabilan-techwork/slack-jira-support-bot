import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.environ["JIRA_BASE_URL"]
AUTH = (os.environ["JIRA_EMAIL"], os.environ["JIRA_API_TOKEN"])
PROJECT_KEY = os.environ["JIRA_PROJECT_KEY"]


def find_user(name):
    """Search Jira users by name. Return the accountId, or None if not found."""
    response = requests.get(
        f"{BASE_URL}/rest/api/3/user/search",
        params={"query": name},
        auth=AUTH,
    )
    response.raise_for_status()
    # Keep only real people (skip apps/bots like the Jira Slack app)
    people = [u for u in response.json() if u.get("accountType") == "atlassian"]
    return people[0]["accountId"] if people else None


def create_issue(summary, issue_type="Task", assignee_id=None, description=None):
    """Create a Jira ticket and return (key, link)."""
    fields = {
        "project": {"key": PROJECT_KEY},
        "summary": summary,
        "issuetype": {"name": issue_type},
    }
    if assignee_id:
        fields["assignee"] = {"id": assignee_id}
    if description:
        # Jira needs ADF: a document with one paragraph containing our text
        fields["description"] = {
            "type": "doc",
            "version": 1,
            "content": [
                {"type": "paragraph", "content": [{"type": "text", "text": description}]}
            ],
        }

    response = requests.post(f"{BASE_URL}/rest/api/3/issue", json={"fields": fields}, auth=AUTH)
    response.raise_for_status()
    key = response.json()["key"]
    return key, f"{BASE_URL}/browse/{key}"