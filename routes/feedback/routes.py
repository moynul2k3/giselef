from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import login_required
from applications.feedback.models import ReviewAndRating
from applications.feedback.schema import ReviewAndRatingCreate, ReviewAndRatingUpdate, serialize_review_and_rating
from applications.user.models import User

router = APIRouter(tags=["Feedback"])


def _payload(data, fk_map: dict[str, str]) -> dict:
    raw = data.model_dump(exclude_unset=True)
    for source, target in fk_map.items():
        if source in raw:
            raw[target] = raw.pop(source)
    return raw


async def _get_or_404(resource_id: int):
    instance = await ReviewAndRating.get_or_none(id=resource_id)
    if not instance:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Review and rating not found")
    return instance


@router.post("/reviews")
async def create_review_and_rating(data: ReviewAndRatingCreate, current_user: User = Depends(login_required)):
    item = await ReviewAndRating.create(**_payload(data, {"reviewee_id": "reviewee_id", "reviewer_id": "reviewer_id"}))
    return {"message": "Review and rating created successfully", "data": serialize_review_and_rating(item)}


@router.get("/reviews")
async def list_reviews(current_user: User = Depends(login_required)):
    return [serialize_review_and_rating(item) for item in await ReviewAndRating.all().order_by("-created_at")]


@router.get("/reviews/{review_id}")
async def get_review_and_rating(review_id: int, current_user: User = Depends(login_required)):
    return serialize_review_and_rating(await _get_or_404(review_id))


@router.patch("/reviews/{review_id}")
async def update_review_and_rating(review_id: int, data: ReviewAndRatingUpdate, current_user: User = Depends(login_required)):
    item = await _get_or_404(review_id)
    await ReviewAndRating.filter(id=item.id).update(**_payload(data, {"reviewee_id": "reviewee_id", "reviewer_id": "reviewer_id"}))
    return {"message": "Review and rating updated successfully", "data": serialize_review_and_rating(await ReviewAndRating.get(id=item.id))}


@router.delete("/reviews/{review_id}")
async def delete_review_and_rating(review_id: int, current_user: User = Depends(login_required)):
    item = await _get_or_404(review_id)
    await item.delete()
    return {"message": "Review and rating deleted successfully"}
