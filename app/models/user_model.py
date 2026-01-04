from datetime import datetime
import bcrypt
from bson import ObjectId

class User:
    def __init__(
        self,
        email,
        password,
        role="USER",
        _id=None,
        created_at=None
    ):
        self._id = str(_id) if _id else None
        self.email = email
        self.password = password
        self.role = role
        self.created_at = created_at or datetime.utcnow()

    def to_dict(self):
        return {
            "id": self._id,
            "email": self.email,
            "role": self.role,
            "created_at": self.created_at.isoformat()
        }

    @staticmethod
    def hash_password(password: str) -> str:
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode(), salt)
        return hashed.decode()

    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        return bcrypt.checkpw(
            password.encode(),
            hashed_password.encode()
        )

    @staticmethod
    def from_mongo(doc: dict):
        return User(
            _id=doc["_id"],
            email=doc["email"],
            password=doc["password"],
            role=doc.get("role", "USER"),
            created_at=doc.get("created_at")
        )
