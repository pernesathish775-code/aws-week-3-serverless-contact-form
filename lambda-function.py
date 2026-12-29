import json

def lambda_handler(event, context):
    body = json.loads(event.get("body", "{}"))
    print("Contact form submission:", json.dumps(body))
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "message": "Submission received",
            "data": body
        })
    }
