from datetime import datetime
from app.models.user_model import User
from db import get_collection
from app.utils.exceptions import (
    AppException,
    UnauthorizedException,
    ConflictException
)
from pymongo.errors import DuplicateKeyError

class AuthService:
    def __init__(self):
        self.collection = get_collection("users")
        self.collection.create_index("email", unique=True)

    def register_user(self, email, password):
        if not email or not password:
            raise AppException("Email and password are required")

        hashed_password = User.hash_password(password)

        new_user = {
            "email": email,
            "password": hashed_password,
            "role": "USER",
            "created_at": datetime.utcnow()
        }

        try:
            result = self.collection.insert_one(new_user)
        except DuplicateKeyError:
            raise ConflictException("User already exists")

        new_user["_id"] = str(result.inserted_id)
        del new_user["password"]

        return new_user

    def get_all_users(self):
        users = []

        for user in self.collection.find():
            user["_id"] = str(user["_id"])
            del user["password"]
            users.append(user)

        return users

    def login_user(self, email, password):
        if not email or not password:
            raise AppException("Email and password are required")

        user_doc = self.collection.find_one({"email": email})

        if not user_doc:
            raise UnauthorizedException("Invalid email or password")

        if not User.verify_password(password, user_doc["password"]):
            raise UnauthorizedException("Invalid email or password")

        user = User.from_mongo(user_doc)
        user._id = str(user_doc["_id"])

        return user
