from flask import Blueprint, request
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    jwt_required,
    get_jwt,
    get_jwt_identity
)
from app.utils.responses import success_response
from app.utils.validators import is_valid_email
from app.services.auth_service import AuthService
from app.decorators.roles import roles_required
from app.extensions.token_blocklist import token_blocklist
from app.extensions.limiter import limiter
from app.utils.logger import logger
from app.utils.exceptions import AppException

auth_bp = Blueprint("auth", __name__)
auth_service = AuthService()

@auth_bp.route("/register", methods=["POST"])
def register_user():
    data = request.get_json()
    if not data:
        raise AppException("Missing required parameters")

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        raise AppException("Email and password are required")

    if not is_valid_email(email):
        raise AppException("Invalid email format")

    user = auth_service.register_user(email, password)

    return success_response(
        "User registered successfully",
        {"email": user["email"]},
        201
    )

@auth_bp.route("/get-all-user", methods=["GET"])
@jwt_required()
@roles_required("ADMIN")
def get_all_user():
    users = auth_service.get_all_users()

    return success_response(
        "Users fetched successfully",
        users
    )

@auth_bp.route("/login", methods=["POST"])
@limiter.limit("5 per minute")
def login_user():
    data = request.get_json()
    if not data:
        raise AppException("Missing required parameters")

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        raise AppException("Email and password are required")

    if not is_valid_email(email):
        logger.warning(f"Invalid login attempt: {email}")
        raise AppException("Invalid email format")

    logger.info(f"User login attempt: {email}")

    user = auth_service.login_user(email, password)

    access_token = create_access_token(
        identity=user.email,
        additional_claims={"role": user.role}
    )

    refresh_token = create_refresh_token(identity=user.email)

    return success_response(
        "User logged in successfully",
        {
            "access_token": access_token,
            "refresh_token": refresh_token
        }
    )

@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def get_me():
    claims = get_jwt()
    identity = get_jwt_identity()

    return success_response(
        "User profile fetched successfully",
        {
            "email": identity,
            "role": claims.get("role")
        }
    )


@auth_bp.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    identity = get_jwt_identity()
    claims = get_jwt()

    new_access_token = create_access_token(
        identity=identity,
        additional_claims={"role": claims.get("role")}
    )

    return success_response(
        "Token refreshed",
        {"access_token": new_access_token}
    )


@auth_bp.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    jti = get_jwt()["jti"]
    token_blocklist.add(jti)

    return success_response("Logged out successfully")

@auth_bp.route("/", methods=["GET"])
@limiter.limit("5 per minute")
def auth_route():
    return success_response("This is Auth Route")
