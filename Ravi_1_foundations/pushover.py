
import requests
from dotenv import load_dotenv
load_dotenv(override=True)


pushover_user    = "u3rasowzq3rx7md6fnxuqvzrkinnim"
pushover_token   = "avy3peketo41qtz89pamadtwha47g8"
pushover_url = "https://api.pushover.net/1/messages.json"



def pushover_push(message):

    if pushover_user:
        if pushover_user.startswith("u"):
            print("Pushover user found and looks good")
        else:
            print("Pushover user found but doesn't start with u")
    else:
        print("Pushover user not found")

    if pushover_token:
        if pushover_token.startswith("a"):
            print("Pushover token found and looks good")
        else:
            print("Pushover token found but doesn't start with a")
    else:
        print("Pushover token not found")


    payload = {"user": pushover_user, "token": pushover_token, "message": message}
    requests.post(pushover_url, data=payload)


# ------------------------------------------------------
