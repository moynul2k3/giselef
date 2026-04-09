from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from applications.profiles.models import Education, Language, PaymentInfo, StoreProfile, VAProfile, WorkExperience


class ORMBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class VAProfileCreate(BaseModel):
    va_id: UUID
    professional_role: Optional[str] = None
    job_title: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    bio: Optional[str] = None
    hourly_rate: Optional[float] = None
    profile_photo: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    country: Optional[str] = None
    street_address: Optional[str] = None
    suit: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    zip_code: Optional[str] = None
    phone: Optional[str] = None
    current_balance: Optional[float] = 0


class VAProfileUpdate(BaseModel):
    va_id: Optional[UUID] = None
    professional_role: Optional[str] = None
    job_title: Optional[str] = None
    skills: Optional[List[str]] = None
    bio: Optional[str] = None
    hourly_rate: Optional[float] = None
    profile_photo: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    country: Optional[str] = None
    street_address: Optional[str] = None
    suit: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    zip_code: Optional[str] = None
    phone: Optional[str] = None
    current_balance: Optional[float] = None


class WorkExperienceCreate(BaseModel):
    profile_id: int
    title: Optional[str] = None
    company_name: Optional[str] = None
    location: Optional[str] = None
    country: Optional[str] = None
    currently_working_this_role: Optional[bool] = False
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    description: Optional[str] = None


class WorkExperienceUpdate(BaseModel):
    profile_id: Optional[int] = None
    title: Optional[str] = None
    company_name: Optional[str] = None
    location: Optional[str] = None
    country: Optional[str] = None
    currently_working_this_role: Optional[bool] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    description: Optional[str] = None


class EducationCreate(BaseModel):
    profile_id: int
    school: Optional[str] = None
    degree: Optional[str] = None
    field_of_study: Optional[str] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None
    description: Optional[str] = None


class EducationUpdate(BaseModel):
    profile_id: Optional[int] = None
    school: Optional[str] = None
    degree: Optional[str] = None
    field_of_study: Optional[str] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None
    description: Optional[str] = None


class LanguageCreate(BaseModel):
    profile_id: int
    name: str
    proficiency_level: str


class LanguageUpdate(BaseModel):
    profile_id: Optional[int] = None
    name: Optional[str] = None
    proficiency_level: Optional[str] = None


class StoreProfileCreate(BaseModel):
    merchant_id: UUID
    company_name: Optional[str] = None
    category: Optional[str] = None
    contact_email: Optional[str] = None
    phone: Optional[str] = None
    store_logo: Optional[str] = None
    description: Optional[str] = None
    website: Optional[str] = None
    owner_full_name: Optional[str] = None
    nid_or_passport: Optional[str] = None
    upload_id_document: Optional[str] = None
    upload_profile_photo: Optional[str] = None
    email_verified: Optional[bool] = False
    phone_verified: Optional[bool] = False
    KYC_documents: Optional[bool] = False


class StoreProfileUpdate(BaseModel):
    merchant_id: Optional[UUID] = None
    company_name: Optional[str] = None
    category: Optional[str] = None
    contact_email: Optional[str] = None
    phone: Optional[str] = None
    store_logo: Optional[str] = None
    description: Optional[str] = None
    website: Optional[str] = None
    owner_full_name: Optional[str] = None
    nid_or_passport: Optional[str] = None
    upload_id_document: Optional[str] = None
    upload_profile_photo: Optional[str] = None
    email_verified: Optional[bool] = None
    phone_verified: Optional[bool] = None
    KYC_documents: Optional[bool] = None


class PaymentInfoCreate(BaseModel):
    profile_id: int
    account_name: Optional[str] = None
    account_number: Optional[str] = None
    bank_name: Optional[str] = None


class PaymentInfoUpdate(BaseModel):
    profile_id: Optional[int] = None
    account_name: Optional[str] = None
    account_number: Optional[str] = None
    bank_name: Optional[str] = None


class VAProfileOut(ORMBase):
    id: int
    va_id: UUID
    professional_role: Optional[str]
    job_title: Optional[str]
    skills: List[str]
    bio: Optional[str]
    hourly_rate: Optional[float]
    profile_photo: Optional[str]
    date_of_birth: Optional[datetime]
    country: Optional[str]
    street_address: Optional[str]
    suit: Optional[str]
    city: Optional[str]
    state: Optional[str]
    zip_code: Optional[str]
    phone: Optional[str]
    current_balance: float
    updated_at: datetime
    created_at: datetime


class WorkExperienceOut(ORMBase):
    id: int
    profile_id: int
    title: Optional[str]
    company_name: Optional[str]
    location: Optional[str]
    country: Optional[str]
    currently_working_this_role: bool
    start_date: Optional[datetime]
    end_date: Optional[datetime]
    description: Optional[str]


class EducationOut(ORMBase):
    id: int
    profile_id: int
    school: Optional[str]
    degree: Optional[str]
    field_of_study: Optional[str]
    date_from: Optional[datetime]
    date_to: Optional[datetime]
    description: Optional[str]


class LanguageOut(ORMBase):
    id: int
    profile_id: int
    name: str
    proficiency_level: str


class StoreProfileOut(ORMBase):
    id: int
    merchant_id: UUID
    company_name: Optional[str]
    category: Optional[str]
    contact_email: Optional[str]
    phone: Optional[str]
    store_logo: Optional[str]
    description: Optional[str]
    website: Optional[str]
    owner_full_name: Optional[str]
    nid_or_passport: Optional[str]
    upload_id_document: Optional[str]
    upload_profile_photo: Optional[str]
    email_verified: bool
    phone_verified: bool
    KYC_documents: bool
    updated_at: datetime
    created_at: datetime


class PaymentInfoOut(ORMBase):
    id: int
    profile_id: int
    account_name: Optional[str]
    account_number: Optional[str]
    bank_name: Optional[str]


def serialize_va_profile(instance: VAProfile) -> VAProfileOut:
    return VAProfileOut.model_validate(
        {
            "id": instance.id,
            "va_id": instance.va_id,
            "professional_role": instance.professional_role,
            "job_title": instance.job_title,
            "skills": instance.skills or [],
            "bio": instance.bio,
            "hourly_rate": instance.hourly_rate,
            "profile_photo": instance.profile_photo,
            "date_of_birth": instance.date_of_birth,
            "country": instance.country,
            "street_address": instance.street_address,
            "suit": instance.suit,
            "city": instance.city,
            "state": instance.state,
            "zip_code": instance.zip_code,
            "phone": instance.phone,
            "current_balance": instance.current_balance,
            "updated_at": instance.updated_at,
            "created_at": instance.created_at,
        }
    )


def serialize_work_experience(instance: WorkExperience) -> WorkExperienceOut:
    return WorkExperienceOut.model_validate(
        {
            "id": instance.id,
            "profile_id": instance.profile_id,
            "title": instance.title,
            "company_name": instance.company_name,
            "location": instance.location,
            "country": instance.country,
            "currently_working_this_role": instance.currently_working_this_role,
            "start_date": instance.start_date,
            "end_date": instance.end_date,
            "description": instance.description,
        }
    )


def serialize_education(instance: Education) -> EducationOut:
    return EducationOut.model_validate(
        {
            "id": instance.id,
            "profile_id": instance.profile_id,
            "school": instance.school,
            "degree": instance.degree,
            "field_of_study": instance.field_of_study,
            "date_from": instance.date_from,
            "date_to": instance.date_to,
            "description": instance.description,
        }
    )


def serialize_language(instance: Language) -> LanguageOut:
    return LanguageOut.model_validate(
        {
            "id": instance.id,
            "profile_id": instance.profile_id,
            "name": instance.name,
            "proficiency_level": instance.proficiency_level,
        }
    )


def serialize_store_profile(instance: StoreProfile) -> StoreProfileOut:
    return StoreProfileOut.model_validate(
        {
            "id": instance.id,
            "merchant_id": instance.merchant_id,
            "company_name": instance.company_name,
            "category": instance.category,
            "contact_email": instance.contact_email,
            "phone": instance.phone,
            "store_logo": instance.store_logo,
            "description": instance.description,
            "website": instance.website,
            "owner_full_name": instance.owner_full_name,
            "nid_or_passport": instance.nid_or_passport,
            "upload_id_document": instance.upload_id_document,
            "upload_profile_photo": instance.upload_profile_photo,
            "email_verified": instance.email_verified,
            "phone_verified": instance.phone_verified,
            "KYC_documents": instance.KYC_documents,
            "updated_at": instance.updated_at,
            "created_at": instance.created_at,
        }
    )


def serialize_payment_info(instance: PaymentInfo) -> PaymentInfoOut:
    return PaymentInfoOut.model_validate(
        {
            "id": instance.id,
            "profile_id": instance.profile_id,
            "account_name": instance.account_name,
            "account_number": instance.account_number,
            "bank_name": instance.bank_name,
        }
    )
