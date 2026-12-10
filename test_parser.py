from message_parser import parse_message

examples = [
    "please create a jira ticket and assign to Kabilan to fix the login page issue",
    "create a bug ticket for the dashboard crash and assign it to Kabilan",
    "create ticket: Fix login page issue | assign: Kabilan",
    "Login page is slow - please create a ticket and assign to Kabilan",
    "hey could you raise a bug about broken signup emails?",
    "Please create a Jira ticket and assign to Kabilan. to fix the audit logs page in the admin app",
    "hello",
]

for text in examples:
    print(text)
    print("   ->", parse_message(text))