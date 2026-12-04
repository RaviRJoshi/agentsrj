
import os
import requests
from dotenv import load_dotenv

load_dotenv(override=True)

def pushover_push(message) -> requests.Response | None:

    pushover_user =  os.getenv("pushover_user")
    pushover_token = os.getenv("pushover_token")
    pushover_url = os.getenv("pushover_url")

    if not pushover_user:
        print("Pushover user not found")
    elif not pushover_user.startswith("u"):
        print("Pushover user found but doesn't start with u")
    
    if not pushover_token:
        print("Pushover token not found")
    elif not pushover_token.startswith("a"):
        print("Pushover token found but doesn't start with a")


    payload = {"user": pushover_user, "token": pushover_token, "message": message}
    return requests.post(pushover_url, data=payload)


# if __name__=="__main__":
#     response: requests.Response | None = None
#     response = pushover_push("What a beautiful day!")
#     print(response)
