from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from applications.jobs.models import CancellationRequest, Post, Proposal, SavedPost, Task


class ORMBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class PostCreate(BaseModel):
    title: str
    description: Optional[str] = None
    merchant_id: Optional[UUID] = None
    va_id: Optional[UUID] = None
    task_type: Optional[str] = None
    experience_level: Optional[str] = None
    status: Optional[str] = "open"
    budget: Optional[float] = None
    category: Optional[str] = None
    required_skills: List[str] = Field(default_factory=list)
    estimate_duration: Optional[int] = None
    attachedments: List[dict] = Field(default_factory=list)
    end_date: Optional[datetime] = None


class PostUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    merchant_id: Optional[UUID] = None
    va_id: Optional[UUID] = None
    task_type: Optional[str] = None
    experience_level: Optional[str] = None
    status: Optional[str] = None
    budget: Optional[float] = None
    category: Optional[str] = None
    required_skills: Optional[List[str]] = None
    estimate_duration: Optional[int] = None
    attachedments: Optional[List[dict]] = None
    end_date: Optional[datetime] = None


class TaskCreate(BaseModel):
    post_id: int
    title: str
    description: Optional[str] = None
    per_task_budget: Optional[float] = None
    status: Optional[str] = "not started"
    due_date: Optional[datetime] = None


class TaskUpdate(BaseModel):
    post_id: Optional[int] = None
    title: Optional[str] = None
    description: Optional[str] = None
    per_task_budget: Optional[float] = None
    status: Optional[str] = None
    due_date: Optional[datetime] = None


class ProposalCreate(BaseModel):
    va_id: UUID
    post_id: int
    expected_price: Optional[float] = None
    expected_timeline: Optional[datetime] = None
    cover_leter: Optional[str] = None
    attached_file: Optional[str] = None
    accepted_at: Optional[datetime] = None


class ProposalUpdate(BaseModel):
    va_id: Optional[UUID] = None
    post_id: Optional[int] = None
    expected_price: Optional[float] = None
    expected_timeline: Optional[datetime] = None
    cover_leter: Optional[str] = None
    attached_file: Optional[str] = None
    accepted_at: Optional[datetime] = None


class SavedPostCreate(BaseModel):
    user_id: UUID
    post_id: int


class SavedPostUpdate(BaseModel):
    user_id: Optional[UUID] = None
    post_id: Optional[int] = None


class CancellationRequestCreate(BaseModel):
    va_id: UUID
    post_id: int
    reason: Optional[str] = None
    additional_details: Optional[str] = None
    canceled_at: Optional[datetime] = None


class CancellationRequestUpdate(BaseModel):
    va_id: Optional[UUID] = None
    post_id: Optional[int] = None
    reason: Optional[str] = None
    additional_details: Optional[str] = None
    canceled_at: Optional[datetime] = None


class PostOut(ORMBase):
    id: int
    title: str
    description: Optional[str]
    merchant_id: UUID
    va_id: UUID
    task_type: Optional[str]
    experience_level: Optional[str]
    status: str
    budget: Optional[float]
    category: Optional[str]
    required_skills: List[str]
    estimate_duration: Optional[int]
    attachedments: List[dict]
    end_date: Optional[datetime]
    updated_at: datetime
    created_at: datetime


class TaskOut(ORMBase):
    id: int
    post_id: int
    title: str
    description: Optional[str]
    per_task_budget: Optional[float]
    status: str
    due_date: Optional[datetime]
    created_at: datetime


class ProposalOut(ORMBase):
    id: int
    va_id: UUID
    post_id: int
    expected_price: Optional[float]
    expected_timeline: Optional[datetime]
    cover_leter: Optional[str]
    attached_file: Optional[str]
    submitted_at: datetime
    accepted_at: Optional[datetime]


class SavedPostOut(ORMBase):
    id: int
    user_id: UUID
    post_id: int
    saved_at: datetime


class CancellationRequestOut(ORMBase):
    id: int
    va_id: UUID
    post_id: int
    reason: Optional[str]
    additional_details: Optional[str]
    canceled_at: Optional[datetime]
    created_at: datetime


def serialize_post(instance: Post) -> PostOut:
    return PostOut.model_validate(
        {
            "id": instance.id,
            "title": instance.title,
            "description": instance.description,
            "merchant_id": instance.merchant_id,
            "va_id": instance.va_id,
            "task_type": instance.task_type,
            "experience_level": instance.experience_level,
            "status": instance.status,
            "budget": instance.budget,
            "category": instance.category,
            "required_skills": instance.required_skills or [],
            "estimate_duration": instance.estimate_duration,
            "attachedments": instance.attachedments or [],
            "end_date": instance.end_date,
            "updated_at": instance.updated_at,
            "created_at": instance.created_at,
        }
    )


def serialize_task(instance: Task) -> TaskOut:
    return TaskOut.model_validate(
        {
            "id": instance.id,
            "post_id": instance.post_id,
            "title": instance.title,
            "description": instance.description,
            "per_task_budget": instance.per_task_budget,
            "status": instance.status,
            "due_date": instance.due_date,
            "created_at": instance.created_at,
        }
    )


def serialize_proposal(instance: Proposal) -> ProposalOut:
    return ProposalOut.model_validate(
        {
            "id": instance.id,
            "va_id": instance.va_id,
            "post_id": instance.post_id,
            "expected_price": instance.expected_price,
            "expected_timeline": instance.expected_timeline,
            "cover_leter": instance.cover_leter,
            "attached_file": instance.attached_file,
            "submitted_at": instance.submitted_at,
            "accepted_at": instance.accepted_at,
        }
    )


def serialize_saved_post(instance: SavedPost) -> SavedPostOut:
    return SavedPostOut.model_validate(
        {
            "id": instance.id,
            "user_id": instance.user_id,
            "post_id": instance.post_id,
            "saved_at": instance.saved_at,
        }
    )


def serialize_cancellation_request(instance: CancellationRequest) -> CancellationRequestOut:
    return CancellationRequestOut.model_validate(
        {
            "id": instance.id,
            "va_id": instance.va_id,
            "post_id": instance.post_id,
            "reason": instance.reason,
            "additional_details": instance.additional_details,
            "canceled_at": instance.canceled_at,
            "created_at": instance.created_at,
        }
    )
