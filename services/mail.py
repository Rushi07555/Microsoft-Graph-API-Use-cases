import requests
from auth.auth import get_access_token
from config import GRAPH_API_ENDPOINT



def get_emails():
    token = get_access_token()
    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(
        f"{GRAPH_API_ENDPOINT}/me/messages",
        headers=headers
    )

    return response.json()
