from tortoise import fields, models


class VAProfile(models.Model):
    id = fields.IntField(pk=True)
    va = fields.OneToOneField("models.User", related_name="va_profile", on_delete=fields.CASCADE)
    professional_role = fields.CharField(max_length=255, null=True)
    job_title = fields.CharField(max_length=255, null=True)
    skills = fields.JSONField(default=list)
    bio = fields.TextField(null=True)
    hourly_rate = fields.FloatField(null=True)
    profile_photo = fields.CharField(max_length=500, null=True)
    date_of_birth = fields.DatetimeField(null=True)
    country = fields.CharField(max_length=100, null=True)
    street_address = fields.CharField(max_length=255, null=True)
    suit = fields.CharField(max_length=100, null=True)
    city = fields.CharField(max_length=100, null=True)
    state = fields.CharField(max_length=100, null=True)
    zip_code = fields.CharField(max_length=50, null=True)
    phone = fields.CharField(max_length=50, null=True)
    current_balance = fields.FloatField(default=0)
    updated_at = fields.DatetimeField(auto_now=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "va_profile"


class WorkExperience(models.Model):
    id = fields.IntField(pk=True)
    profile = fields.ForeignKeyField("models.VAProfile", related_name="work_experiences", on_delete=fields.CASCADE)
    title = fields.CharField(max_length=255, null=True)
    company_name = fields.CharField(max_length=255, null=True)
    location = fields.CharField(max_length=255, null=True)
    country = fields.CharField(max_length=100, null=True)
    currently_working_this_role = fields.BooleanField(default=False)
    start_date = fields.DatetimeField(null=True)
    end_date = fields.DatetimeField(null=True)
    description = fields.TextField(null=True)

    class Meta:
        table = "work_experience"


class Education(models.Model):
    id = fields.IntField(pk=True)
    profile = fields.ForeignKeyField("models.VAProfile", related_name="educations", on_delete=fields.CASCADE)
    school = fields.CharField(max_length=255, null=True)
    degree = fields.CharField(max_length=255, null=True)
    field_of_study = fields.CharField(max_length=255, null=True)
    date_from = fields.DatetimeField(null=True)
    date_to = fields.DatetimeField(null=True)
    description = fields.TextField(null=True)

    class Meta:
        table = "education"


class Language(models.Model):
    id = fields.IntField(pk=True)
    profile = fields.ForeignKeyField("models.VAProfile", related_name="languages", on_delete=fields.CASCADE)
    name = fields.CharField(max_length=100)
    proficiency_level = fields.CharField(max_length=50)

    class Meta:
        table = "language"


class StoreProfile(models.Model):
    id = fields.IntField(pk=True)
    merchant = fields.OneToOneField("models.User", related_name="store_profile", on_delete=fields.CASCADE)
    company_name = fields.CharField(max_length=255, null=True)
    category = fields.CharField(max_length=100, null=True)
    contact_email = fields.CharField(max_length=255, null=True)
    phone = fields.CharField(max_length=50, null=True)
    store_logo = fields.CharField(max_length=500, null=True)
    description = fields.TextField(null=True)
    website = fields.CharField(max_length=500, null=True)
    owner_full_name = fields.CharField(max_length=255, null=True)
    nid_or_passport = fields.CharField(max_length=50, null=True)
    upload_id_document = fields.CharField(max_length=500, null=True)
    upload_profile_photo = fields.CharField(max_length=500, null=True)
    email_verified = fields.BooleanField(default=False)
    phone_verified = fields.BooleanField(default=False)
    KYC_documents = fields.BooleanField(default=False)
    updated_at = fields.DatetimeField(auto_now=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "store_profile"


class PaymentInfo(models.Model):
    id = fields.IntField(pk=True)
    profile = fields.OneToOneField("models.StoreProfile", related_name="payment_info", on_delete=fields.CASCADE)
    account_name = fields.CharField(max_length=255, null=True)
    account_number = fields.CharField(max_length=255, null=True)
    bank_name = fields.CharField(max_length=255, null=True)

    class Meta:
        table = "payment_info"
