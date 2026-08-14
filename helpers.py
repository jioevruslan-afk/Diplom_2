from uuid import uuid4


def unique_user_payload() -> dict:
    unique_id = uuid4().hex
    return {
        "email": f"ruslan_{unique_id}@example.com",
        "password": f"Password_{unique_id[:10]}",
        "name": f"Ruslan {unique_id[:8]}",
    }
