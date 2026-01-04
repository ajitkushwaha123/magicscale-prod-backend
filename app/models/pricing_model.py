from datetime import datetime


class Pricing:
    def __init__(
        self,
        title,
        slug,
        badgeText=None,
        subtitle=None,
        quickHighlights=None,
        plans=None,
        isActive=True,
        _id=None,
        created_at=None,
    ):
        self._id = str(_id) if _id else None
        self.title = title
        self.slug = slug
        self.badgeText = badgeText
        self.subtitle = subtitle
        self.quickHighlights = quickHighlights or []
        self.plans = plans or []
        self.isActive = isActive
        self.created_at = created_at or datetime.utcnow()

    def to_dict(self):
        return {
            "id": self._id,
            "title": self.title,
            "slug": self.slug,
            "badgeText": self.badgeText,
            "subtitle": self.subtitle,
            "quickHighlights": self.quickHighlights,
            "plans": self.plans,
            "isActive": self.isActive,
            "created_at": self.created_at.isoformat(),
        }

    @staticmethod
    def from_mongo(doc: dict):
        return Pricing(
            _id=doc.get("_id"),
            title=doc.get("title"),
            slug=doc.get("slug"),
            badgeText=doc.get("badgeText"),
            subtitle=doc.get("subtitle"),
            quickHighlights=doc.get("quickHighlights", []),
            plans=doc.get("plans", []),
            isActive=doc.get("isActive", True),
            created_at=doc.get("created_at"),
        )
