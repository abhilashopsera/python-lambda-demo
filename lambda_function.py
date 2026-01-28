def lambda_handler(event, context):
    """
    SAFE AWS Lambda function
No external libraries
No secrets
No network calls
    """

    name = event.get("name", "World")

    return {
        "statusCode": 200,
        "message": f"Hello {name} from Python Lambda"
    }
