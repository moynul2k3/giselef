from fastapi import APIRouter, Depends, HTTPException, status

from app.auth import login_required
from applications.profiles.models import Education, Language, PaymentInfo, StoreProfile, VAProfile, WorkExperience
from applications.profiles.schema import (
    EducationCreate,
    EducationUpdate,
    LanguageCreate,
    LanguageUpdate,
    PaymentInfoCreate,
    PaymentInfoUpdate,
    StoreProfileCreate,
    StoreProfileUpdate,
    VAProfileCreate,
    VAProfileUpdate,
    WorkExperienceCreate,
    WorkExperienceUpdate,
    serialize_education,
    serialize_language,
    serialize_payment_info,
    serialize_store_profile,
    serialize_va_profile,
    serialize_work_experience,
)
from applications.user.models import User

router = APIRouter(tags=["Profiles"])


def _payload(data, fk_map: dict[str, str]) -> dict:
    raw = data.model_dump(exclude_unset=True)
    for source, target in fk_map.items():
        if source in raw:
            raw[target] = raw.pop(source)
    return raw


async def _get_or_404(model, resource_id: int, label: str):
    instance = await model.get_or_none(id=resource_id)
    if not instance:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{label} not found")
    return instance


@router.post("/va-profiles")
async def create_va_profile(data: VAProfileCreate, current_user: User = Depends(login_required)):
    profile = await VAProfile.create(**_payload(data, {"va_id": "va_id"}))
    return {"message": "VA profile created successfully", "data": serialize_va_profile(profile)}


@router.get("/va-profiles")
async def list_va_profiles(current_user: User = Depends(login_required)):
    return [serialize_va_profile(profile) for profile in await VAProfile.all().order_by("-created_at")]


@router.get("/va-profiles/{profile_id}")
async def get_va_profile(profile_id: int, current_user: User = Depends(login_required)):
    return serialize_va_profile(await _get_or_404(VAProfile, profile_id, "VA profile"))


@router.patch("/va-profiles/{profile_id}")
async def update_va_profile(profile_id: int, data: VAProfileUpdate, current_user: User = Depends(login_required)):
    profile = await _get_or_404(VAProfile, profile_id, "VA profile")
    await VAProfile.filter(id=profile.id).update(**_payload(data, {"va_id": "va_id"}))
    return {"message": "VA profile updated successfully", "data": serialize_va_profile(await VAProfile.get(id=profile.id))}


@router.delete("/va-profiles/{profile_id}")
async def delete_va_profile(profile_id: int, current_user: User = Depends(login_required)):
    profile = await _get_or_404(VAProfile, profile_id, "VA profile")
    await profile.delete()
    return {"message": "VA profile deleted successfully"}


@router.post("/work-experiences")
async def create_work_experience(data: WorkExperienceCreate, current_user: User = Depends(login_required)):
    item = await WorkExperience.create(**_payload(data, {"profile_id": "profile_id"}))
    return {"message": "Work experience created successfully", "data": serialize_work_experience(item)}


@router.get("/work-experiences")
async def list_work_experiences(current_user: User = Depends(login_required)):
    return [serialize_work_experience(item) for item in await WorkExperience.all()]


@router.get("/work-experiences/{item_id}")
async def get_work_experience(item_id: int, current_user: User = Depends(login_required)):
    return serialize_work_experience(await _get_or_404(WorkExperience, item_id, "Work experience"))


@router.patch("/work-experiences/{item_id}")
async def update_work_experience(item_id: int, data: WorkExperienceUpdate, current_user: User = Depends(login_required)):
    item = await _get_or_404(WorkExperience, item_id, "Work experience")
    await WorkExperience.filter(id=item.id).update(**_payload(data, {"profile_id": "profile_id"}))
    return {"message": "Work experience updated successfully", "data": serialize_work_experience(await WorkExperience.get(id=item.id))}


@router.delete("/work-experiences/{item_id}")
async def delete_work_experience(item_id: int, current_user: User = Depends(login_required)):
    item = await _get_or_404(WorkExperience, item_id, "Work experience")
    await item.delete()
    return {"message": "Work experience deleted successfully"}


@router.post("/educations")
async def create_education(data: EducationCreate, current_user: User = Depends(login_required)):
    item = await Education.create(**_payload(data, {"profile_id": "profile_id"}))
    return {"message": "Education created successfully", "data": serialize_education(item)}


@router.get("/educations")
async def list_educations(current_user: User = Depends(login_required)):
    return [serialize_education(item) for item in await Education.all()]


@router.get("/educations/{item_id}")
async def get_education(item_id: int, current_user: User = Depends(login_required)):
    return serialize_education(await _get_or_404(Education, item_id, "Education"))


@router.patch("/educations/{item_id}")
async def update_education(item_id: int, data: EducationUpdate, current_user: User = Depends(login_required)):
    item = await _get_or_404(Education, item_id, "Education")
    await Education.filter(id=item.id).update(**_payload(data, {"profile_id": "profile_id"}))
    return {"message": "Education updated successfully", "data": serialize_education(await Education.get(id=item.id))}


@router.delete("/educations/{item_id}")
async def delete_education(item_id: int, current_user: User = Depends(login_required)):
    item = await _get_or_404(Education, item_id, "Education")
    await item.delete()
    return {"message": "Education deleted successfully"}


@router.post("/languages")
async def create_language(data: LanguageCreate, current_user: User = Depends(login_required)):
    item = await Language.create(**_payload(data, {"profile_id": "profile_id"}))
    return {"message": "Language created successfully", "data": serialize_language(item)}


@router.get("/languages")
async def list_languages(current_user: User = Depends(login_required)):
    return [serialize_language(item) for item in await Language.all()]


@router.get("/languages/{item_id}")
async def get_language(item_id: int, current_user: User = Depends(login_required)):
    return serialize_language(await _get_or_404(Language, item_id, "Language"))


@router.patch("/languages/{item_id}")
async def update_language(item_id: int, data: LanguageUpdate, current_user: User = Depends(login_required)):
    item = await _get_or_404(Language, item_id, "Language")
    await Language.filter(id=item.id).update(**_payload(data, {"profile_id": "profile_id"}))
    return {"message": "Language updated successfully", "data": serialize_language(await Language.get(id=item.id))}


@router.delete("/languages/{item_id}")
async def delete_language(item_id: int, current_user: User = Depends(login_required)):
    item = await _get_or_404(Language, item_id, "Language")
    await item.delete()
    return {"message": "Language deleted successfully"}


@router.post("/store-profiles")
async def create_store_profile(data: StoreProfileCreate, current_user: User = Depends(login_required)):
    profile = await StoreProfile.create(**_payload(data, {"merchant_id": "merchant_id"}))
    return {"message": "Store profile created successfully", "data": serialize_store_profile(profile)}


@router.get("/store-profiles")
async def list_store_profiles(current_user: User = Depends(login_required)):
    return [serialize_store_profile(profile) for profile in await StoreProfile.all().order_by("-created_at")]


@router.get("/store-profiles/{profile_id}")
async def get_store_profile(profile_id: int, current_user: User = Depends(login_required)):
    return serialize_store_profile(await _get_or_404(StoreProfile, profile_id, "Store profile"))


@router.patch("/store-profiles/{profile_id}")
async def update_store_profile(profile_id: int, data: StoreProfileUpdate, current_user: User = Depends(login_required)):
    profile = await _get_or_404(StoreProfile, profile_id, "Store profile")
    await StoreProfile.filter(id=profile.id).update(**_payload(data, {"merchant_id": "merchant_id"}))
    return {"message": "Store profile updated successfully", "data": serialize_store_profile(await StoreProfile.get(id=profile.id))}


@router.delete("/store-profiles/{profile_id}")
async def delete_store_profile(profile_id: int, current_user: User = Depends(login_required)):
    profile = await _get_or_404(StoreProfile, profile_id, "Store profile")
    await profile.delete()
    return {"message": "Store profile deleted successfully"}


@router.post("/payment-infos")
async def create_payment_info(data: PaymentInfoCreate, current_user: User = Depends(login_required)):
    item = await PaymentInfo.create(**_payload(data, {"profile_id": "profile_id"}))
    return {"message": "Payment info created successfully", "data": serialize_payment_info(item)}


@router.get("/payment-infos")
async def list_payment_infos(current_user: User = Depends(login_required)):
    return [serialize_payment_info(item) for item in await PaymentInfo.all()]


@router.get("/payment-infos/{item_id}")
async def get_payment_info(item_id: int, current_user: User = Depends(login_required)):
    return serialize_payment_info(await _get_or_404(PaymentInfo, item_id, "Payment info"))


@router.patch("/payment-infos/{item_id}")
async def update_payment_info(item_id: int, data: PaymentInfoUpdate, current_user: User = Depends(login_required)):
    item = await _get_or_404(PaymentInfo, item_id, "Payment info")
    await PaymentInfo.filter(id=item.id).update(**_payload(data, {"profile_id": "profile_id"}))
    return {"message": "Payment info updated successfully", "data": serialize_payment_info(await PaymentInfo.get(id=item.id))}


@router.delete("/payment-infos/{item_id}")
async def delete_payment_info(item_id: int, current_user: User = Depends(login_required)):
    item = await _get_or_404(PaymentInfo, item_id, "Payment info")
    await item.delete()
    return {"message": "Payment info deleted successfully"}
