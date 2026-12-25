
import json
import uuid
import boto3
from boto3.dynamodb.conditions import Key
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("note")


def response(status, data):
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(data)
    }


def lambda_handler(event, context):
    try:
        # Get authenticated Cognito user
        claims = event["requestContext"]["authorizer"]["jwt"]["claims"]
        user_id = claims["sub"]

        route = event.get("routeKey")
        path = event.get("pathParameters") or {}

        # CREATE NOTE
        if route == "POST /notes":
            body = json.loads(event.get("body") or "{}")
            title = body.get("title")
            content = body.get("content")

            if not title or not content:
                return response(400, {"error": "Title and content required"})

            note = {
                "noteId": str(uuid.uuid4()),
                "userId": user_id,
                "title": title,
                "content": content
            }

            table.put_item(Item=note)
            return response(201, note)

        # GET ALL USER NOTES
        elif route == "GET /notes":
            result = table.query(
                IndexName="userId-index",
                KeyConditionExpression=Key("userId").eq(user_id)
            )
            return response(200, result["Items"])

        # GET ONE NOTE
        elif route == "GET /notes/{id}":
            note_id = path.get("id")
            result = table.get_item(Key={"noteId": note_id})
            note = result.get("Item")

            if not note or note.get("userId") != user_id:
                return response(404, {"error": "Note not found"})

            return response(200, note)

        # UPDATE NOTE
        elif route == "PUT /notes/{id}":
            note_id = path.get("id")
            body = json.loads(event.get("body") or "{}")
            title = body.get("title")
            content = body.get("content")

            if not title or not content:
                return response(400, {"error": "Title and content required"})

            table.update_item(
                Key={"noteId": note_id},
                UpdateExpression="SET title=:t, content=:c",
                ConditionExpression="userId=:u",
                ExpressionAttributeValues={
                    ":t": title,
                    ":c": content,
                    ":u": user_id
                }
            )
            return response(200, {"message": "Note updated"})

        # DELETE NOTE
        elif route == "DELETE /notes/{id}":
            note_id = path.get("id")

            table.delete_item(
                Key={"noteId": note_id},
                ConditionExpression="userId=:u",
                ExpressionAttributeValues={":u": user_id}
            )
            return response(200, {"message": "Note deleted"})

        return response(404, {"error": "Route not found"})

    except ClientError as error:
        if error.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return response(404, {"error": "Note not found"})
        print(error)
        return response(500, {"error": "Database operation failed"})

    except Exception as error:
        print(error)
        return response(500, {"error": "Internal server error"})
