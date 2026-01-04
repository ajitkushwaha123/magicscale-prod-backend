from datetime import datetime
from app.utils.exceptions import ConflictException, AppException
from db import get_collection

class PricingService:
    def __init__(self):
        self.collection = get_collection("pricing")
        # self.collection.create_index("slug", unique=True)

    def add_plan(self, title, slug, badge_text, sub_title, quick_highlights, plans, is_active , created_by):

        if not title or not slug or not plans:
            raise AppException("Title, slug and plans are required")

        if self.collection.find_one({"slug": slug}):
            raise ConflictException("Pricing with this slug already exists")

        new_plan = {
            "title": title,
            "slug": slug,
            "badge_text": badge_text,
            "sub_title": sub_title,
            "quick_highlights": quick_highlights or [],
            "plans": plans,
            "is_active": is_active if is_active is not None else True,
            "created_at": datetime.utcnow(),
            "created_by" : created_by
        }

        result = self.collection.insert_one(new_plan)
        new_plan["_id"] = str(result.inserted_id)

        return new_plan
    
    def get_plan_by_slug(self, slug):
        if not slug:
            raise AppException("Slug is required!")
        
        pricing = self.collection.find_one({"slug": slug})
        if not pricing:
            raise AppException("Pricing plan not found")

        pricing["_id"] = str(pricing["_id"])
        return pricing
    
    

    