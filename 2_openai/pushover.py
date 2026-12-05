
import os

import requests
from dotenv import load_dotenv

load_dotenv(override=True)

def pushover_push(title,message) -> requests.Response | None:

    pushover_user   = os.getenv("pushover_user")
    pushover_token  = os.getenv("pushover_token")
    pushover_url    = os.getenv("pushover_url")

    if not pushover_user or not pushover_token or not pushover_url:
        print("One or more Pushover environment variables are not found")
        return "Pushover environment variables are not found"


    payload = {"user": pushover_user, "token": pushover_token, "title": title, "message": message}
    return requests.post(pushover_url, data=payload)


# if __name__=="__main__":
#     response: requests.Response | None = None
#     response = pushover_push("Test Title", "Test Message")
#     print(response)
