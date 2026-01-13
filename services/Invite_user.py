import requests
from auth.auth import get_access_token
from config import GRAPH_API_ENDPOINT
import json


def invite_user(user_name,user_email,invite_url):
    token = get_access_token()
    user_name = [user_name]

    user_email = [user_email]

    for DisplayName,email in zip(user_name,user_email):
        print('user_name:',DisplayName)
        print('user_email:',email)
        invite_payload = {
            'invitedUserDisplayName': DisplayName,
            'invitedUserEmailAddress': email,
            'inviteRedirectUrl': "https://login.microsoftonline.com/",
            'invitedUserMessageInfo': {
                'customizedMessageBody': 'Welcome to AAM External Supplier Scorecard',
                'messageLanguage': 'en-US'
            },
            "sendInvitationMessage":True
        }

                # Make a POST request to the Graph API with the access token and JSON payload
        headers = {
            'Authorization': 'Bearer ' + token,
            'Content-Type': 'application/json'
        }
        response = requests.post(invite_url, headers=headers, data=json.dumps(invite_payload))
        print('response',response)
        if response.status_code == 201:
            # The request was successful
            print('User invited to the group.')
        else:
            print('Error:', response.text)