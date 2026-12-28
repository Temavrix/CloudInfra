import json
import joblib
import boto3
import hashlib
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

# Load the model once when Lambda initializes
MODEL_PATH = Path(__file__).parent / "email_priority_model.pkl"
model = joblib.load(MODEL_PATH)
# Initialize DynamoDB
dynamodb = boto3.resource("dynamodb", region_name="ap-south-1")
table = dynamodb.Table("NuvinEmailClassifier")  # type: ignore[attr-defined]


def predict_email(subject, body):
    email_text = f"{subject} {body}"

    prediction = model.predict([email_text])[0]
    probabilities = model.predict_proba([email_text])[0]

    confidence = max(probabilities) * 100

    return {
        "priority": str(prediction),
        "confidence": round(float(confidence), 2)
    }


def lambda_handler(event, context):
    try:
        # API Gateway sends the HTTP request body as a string
        body = event.get("body", "{}")

        if event.get("isBase64Encoded"):
            import base64
            body = base64.b64decode(body).decode("utf-8")

        data = json.loads(body) if isinstance(body, str) else body

        # Retrieve authenticated Firebase UID from API Gateway authorizer
        user_id = (
            event.get("requestContext", {})
            .get("authorizer", {})
            .get("lambda", {})
            .get("uid")
        )

        if not user_id:
            return response(401, {"error": "User authentication required"})

        if not isinstance(data, dict):
            raise ValueError("Request must be a JSON object")

        emails = data.get("emails", [])

        if not isinstance(emails, list):
            return response(400, {"error": "Invalid emails format"})

        results = []

        for email in emails:
            if not isinstance(email, dict):
                continue

            subject = email.get("subject", "")
            email_body = email.get("body", "")

            if not isinstance(subject, str) or not isinstance(email_body, str):
                continue

            prediction = predict_email(subject, email_body)

            email_id = email.get("id")

            # Generate a hash to detect changes in email content
            content_hash = hashlib.sha256(
                f"{subject}\n{email_body}".encode("utf-8")
            ).hexdigest()

            cached_item = None

            # Check DynamoDB for an existing classification
            if isinstance(email_id, str) and email_id:
                cached_response = table.get_item(
                    Key={
                        "userId": user_id,
                        "emailId": email_id
                    },
                    ProjectionExpression="#p, confidence, contentHash",
                    ExpressionAttributeNames={
                        "#p": "priority"
                    }
                )

                cached_item = cached_response.get("Item")

            # Reuse the saved prediction if the email has not changed
            if cached_item and cached_item.get("contentHash") == content_hash:

                prediction = {
                    "priority": cached_item["priority"],
                    "confidence": round(float(cached_item["confidence"]), 2)
                }

            else:
                # Classify only new or modified emails
                prediction = predict_email(subject, email_body)

                # Save the new classification
                if isinstance(email_id, str) and email_id:
                    table.put_item(
                        Item={
                            "userId": user_id,
                            "emailId": email_id,
                            "subject": subject,
                            "priority": prediction["priority"],
                            "confidence": Decimal(str(prediction["confidence"])),
                            "classifiedAt": datetime.now(timezone.utc).isoformat(),
                            "contentHash": content_hash,
                            "expiresAt": int(datetime.now(timezone.utc).timestamp()) + (2 * 24 * 60 * 60)
                        }
                    )

            results.append({
                "id": email_id,
                "subject": subject,
                "priority": prediction["priority"],
                "confidence": prediction["confidence"]
            })

        return response(200, {"results": results})

    except (ValueError, json.JSONDecodeError):
        return response(400, {"error": "Invalid JSON request"})

    except Exception:
        print("Email classification failed")
        return response(500, {"error": "Email classification failed"})


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }
