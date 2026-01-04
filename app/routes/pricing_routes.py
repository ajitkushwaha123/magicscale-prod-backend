from flask import Blueprint, request
from app.utils.responses import success_response
from app.services.pricing_service import PricingService
from app.utils.exceptions import AppException , UnauthorizedException
from flask_jwt_extended import jwt_required , get_jwt_identity
from app.decorators.roles import roles_required

pricing_bp = Blueprint("pricing", __name__)
pricing_service = PricingService()

@pricing_bp.route("/", methods=["POST"])
@jwt_required()
@roles_required("ADMIN")
def add_pricing():
    user_email = get_jwt_identity()
    if not user_email:
        raise UnauthorizedException("Please login to continue !")
    
    data = request.get_json()

    if not data:
        raise AppException("Missing required parameters")

    new_plan = pricing_service.add_plan(
        data.get("title"),
        data.get("slug"),
        data.get("badge_text"),
        data.get("sub_title"),
        data.get("quick_highlights"),
        data.get("plans"),
        data.get("is_active"),
        created_by = user_email
    )

    return success_response(
        "Pricing added successfully",
        new_plan,
        201
    )

@pricing_bp.route("/", methods=["GET"])
def get_pricing_plans_by_slug():
    slug = request.args.get("slug")

    if not slug:
        raise AppException("Slug is required!")

    pricing_plans = pricing_service.get_plan_by_slug(slug)

    return success_response(
        "Pricing plans fetched successfully",
        pricing_plans
    )