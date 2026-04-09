from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict

from applications.feedback.models import ReviewAndRating


class ORMBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class ReviewAndRatingCreate(BaseModel):
    reviewee_id: UUID
    reviewer_id: UUID
    review: Optional[str] = None
    ratings: float


class ReviewAndRatingUpdate(BaseModel):
    reviewee_id: Optional[UUID] = None
    reviewer_id: Optional[UUID] = None
    review: Optional[str] = None
    ratings: Optional[float] = None


class ReviewAndRatingOut(ORMBase):
    id: int
    reviewee_id: UUID
    reviewer_id: UUID
    review: Optional[str]
    ratings: float
    updated_at: datetime
    created_at: datetime


def serialize_review_and_rating(instance: ReviewAndRating) -> ReviewAndRatingOut:
    return ReviewAndRatingOut.model_validate(
        {
            "id": instance.id,
            "reviewee_id": instance.reviewee_id,
            "reviewer_id": instance.reviewer_id,
            "review": instance.review,
            "ratings": instance.ratings,
            "updated_at": instance.updated_at,
            "created_at": instance.created_at,
        }
    )
