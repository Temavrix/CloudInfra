import os
import time

from google.oauth2 import id_token
from google.auth.transport.requests import Request

PROJECT_ID = os.environ["FIREBASE_PROJECT_ID"]
EXPECTED_ISSUER = f"https://securetoken.google.com/{PROJECT_ID}"

google_request = Request()


def lambda_handler(event, context):
    headers = event.get("headers") or {}

    authorization = next(
        (
            value
            for key, value in headers.items()
            if key.lower() == "authorization"
        ),
        None
    )

    if not isinstance(authorization, str):
        return {"isAuthorized": False}

    if not authorization.startswith("Bearer "):
        return {"isAuthorized": False}

    token = authorization[7:].strip()

    if not token:
        return {"isAuthorized": False}

    try:
        claims = id_token.verify_firebase_token(
            token,
            google_request,
            audience=PROJECT_ID
        )

        if claims.get("iss") != EXPECTED_ISSUER:
            raise ValueError("Invalid token issuer")

        uid = claims.get("sub")
        auth_time = claims.get("auth_time")

        if not isinstance(uid, str) or not uid:
            raise ValueError("Invalid user ID")

        if not isinstance(auth_time, (int, float)):
            raise ValueError("Invalid authentication time")

        if auth_time > time.time():
            raise ValueError("Authentication time is in the future")

        return {
            "isAuthorized": True,
            "context": {
                "uid": uid
            }
        }

    except Exception as error:
        print(f"Firebase authentication failed: {type(error).__name__}")
        return {"isAuthorized": False}
