from flask_jwt_extended import JWTManager
from app.extensions.token_blocklist import token_blocklist

jwt = JWTManager()

@jwt.token_in_blocklist_loader
def check_if_token_revoked(jwt_header , jwt_payload):
    return jwt_payload["jti"] in token_blocklist