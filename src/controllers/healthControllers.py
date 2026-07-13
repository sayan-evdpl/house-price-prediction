from fastapi import status

def health_check():
    return {
        "statusCode": status.HTTP_200_OK,
        "message": "API is healthy"
    }