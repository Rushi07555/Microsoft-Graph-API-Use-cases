from services.users import get_users
from services.mail import get_emails
from services.files import get_files 
from services.Invite_user import invite_user
from config import GRAPH_API_ENDPOINT

def display_users():
    users = get_users()
    print("Users List:")
    for user in users.get("value", []):
        print(f"- {user.get('displayName')} ({user.get('mail')})")

def display_emails():
    emails = get_emails()
    print("\nEmails List:") 
    for email in emails.get("value", []):
        print(f"- From: {email.get('from', {}).get('emailAddress', {}).get('name')} Subject: {email.get('subject')}")

def display_files():
    files = get_files()
    print("\nFiles List:")
    for file in files.get("value", []):
        print(f"- {file.get('name')} (Type: {file.get('file', {}).get('mimeType', 'Folder')})")

def handle_invite():
    # Example usage of invite_user function
    user_name = "John Doe"  
    user_email = "John.Doe@abc.com"
    invite_url = f"{GRAPH_API_ENDPOINT}/invitations"
    invite_user(user_name, user_email, invite_url)

def main():
    display_users()
    display_emails()
    display_files()
    handle_invite()


if __name__ == "__main__":
    main()
