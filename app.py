import os
import re
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from jira_client import create_issue, find_user
from message_parser import parse_message
from description_builder import build_description

load_dotenv()

app = App(token=os.environ["SLACK_BOT_TOKEN"])

HELP = (
    "Hi! Ask me like this:\n"
    "• `@support create a ticket to fix the login page and assign to Kabilan`\n"
    "• `@support raise a bug about broken signup emails`"
)


@app.event("app_mention")
def handle_mention(event, say):
    thread = event["ts"]
    text = re.sub(r"<@[A-Z0-9]+>", "", event["text"]).strip()

    request = parse_message(text)
    if request is None:
        say(text=HELP, thread_ts=thread)
        return
    if not request["summary"]:
        say(text="What should the ticket be about? e.g. `@support create a ticket to fix the login page`", thread_ts=thread)
        return

    try:
        assignee_id = None
        if request["assignee"]:
            assignee_id = find_user(request["assignee"])
            if not assignee_id:
                say(text=f"⚠️ I couldn't find a Jira user named *{request['assignee']}*. No ticket created.", thread_ts=thread)
                return

        description = build_description(request["summary"], request["type"])
        key, link = create_issue(
            request["summary"],
            issue_type=request["type"],
            assignee_id=assignee_id,
            description=description,
        )

        message = f"✅ Created {request['type'].lower()} *{key}*: {request['summary']}"
        if request["assignee"]:
            message += f" → assigned to *{request['assignee']}*"
        say(text=f"{message}\n{link}", thread_ts=thread)
    except Exception as e:
        say(text=f"❌ Could not create ticket: {e}", thread_ts=thread)


if __name__ == "__main__":
    print("⚡ Support bot is running...")
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()