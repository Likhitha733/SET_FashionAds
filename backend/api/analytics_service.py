"""Real ad analytics: counts views, clicks and conversions recorded through the API."""
from typing import Optional

from sqlalchemy.orm import Session

from backend.db import models


def _rates(views: int, clicks: int, conversions: int) -> dict:
    return {
        "ctr": round(clicks / views * 100, 2) if views else 0.0,
        "cvr": round(conversions / clicks * 100, 2) if clicks else 0.0,
    }


def _bump(ad_id: int, db: Session, field: str) -> bool:
    ad = db.query(models.Ad).filter(models.Ad.id == ad_id).first()
    if ad is None:
        return False
    setattr(ad, field, (getattr(ad, field) or 0) + 1)
    db.commit()
    return True


def record_view(ad_id: int, db: Session) -> bool:
    return _bump(ad_id, db, "views")


def record_click(ad_id: int, db: Session) -> bool:
    return _bump(ad_id, db, "clicks")


def record_conversion(ad_id: int, db: Session) -> bool:
    return _bump(ad_id, db, "conversions")


def get_ad_analytics(ad_id: int, db: Session) -> Optional[dict]:
    ad = db.query(models.Ad).filter(models.Ad.id == ad_id).first()
    if ad is None:
        return None
    views, clicks, conv = ad.views or 0, ad.clicks or 0, ad.conversions or 0
    return {"ad_id": ad.id, "views": views, "clicks": clicks, "conversions": conv,
            **_rates(views, clicks, conv)}


def get_user_totals(user_id: int, db: Session) -> dict:
    ads = db.query(models.Ad).filter(models.Ad.user_id == user_id).all()
    views = sum(a.views or 0 for a in ads)
    clicks = sum(a.clicks or 0 for a in ads)
    conv = sum(a.conversions or 0 for a in ads)
    return {"total_ads": len(ads), "total_views": views, "total_clicks": clicks,
            "total_conversions": conv, **_rates(views, clicks, conv)}


def compare_ab_variants(parent_ad_id: int, db: Session) -> dict:
    ads = db.query(models.Ad).filter(
        (models.Ad.id == parent_ad_id) | (models.Ad.parent_ad_id == parent_ad_id)
    ).all()
    variants = [{"ad_id": a.id, "variant": a.variant_name, **get_ad_analytics(a.id, db)} for a in ads]
    best = max(variants, key=lambda v: v["ctr"], default=None)
    return {"parent_ad_id": parent_ad_id, "variants": variants,
            "leader": best["variant"] if best and best["views"] else None}
