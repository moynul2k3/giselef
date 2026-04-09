from tortoise import fields, models


class Post(models.Model):
    id = fields.IntField(pk=True)
    title = fields.CharField(max_length=255)
    description = fields.TextField(null=True)
    merchant = fields.ForeignKeyField("models.User", related_name="merchant_posts", on_delete=fields.CASCADE)
    va = fields.ForeignKeyField("models.User", related_name="va_posts", on_delete=fields.CASCADE)
    task_type = fields.CharField(max_length=50, null=True)
    experience_level = fields.CharField(max_length=100, null=True)
    status = fields.CharField(max_length=50, default="open")
    budget = fields.FloatField(null=True)
    category = fields.CharField(max_length=100, null=True)
    required_skills = fields.JSONField(default=list)
    estimate_duration = fields.IntField(null=True)
    attachedments = fields.JSONField(default=list)
    end_date = fields.DatetimeField(null=True)
    updated_at = fields.DatetimeField(auto_now=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "posts"
        ordering = ["-created_at"]


class Task(models.Model):
    id = fields.IntField(pk=True)
    post = fields.ForeignKeyField("models.Post", related_name="tasks", on_delete=fields.CASCADE)
    title = fields.CharField(max_length=255)
    description = fields.TextField(null=True)
    per_task_budget = fields.FloatField(null=True)
    status = fields.CharField(max_length=50, default="not started")
    due_date = fields.DatetimeField(null=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "tasks"
        ordering = ["-created_at"]


class Proposal(models.Model):
    id = fields.IntField(pk=True)
    va = fields.ForeignKeyField("models.User", related_name="proposals", on_delete=fields.CASCADE)
    post = fields.ForeignKeyField("models.Post", related_name="proposals", on_delete=fields.CASCADE)
    expected_price = fields.FloatField(null=True)
    expected_timeline = fields.DatetimeField(null=True)
    cover_leter = fields.TextField(null=True)
    attached_file = fields.CharField(max_length=500, null=True)
    submitted_at = fields.DatetimeField(auto_now_add=True)
    accepted_at = fields.DatetimeField(null=True)

    class Meta:
        table = "proposal"
        ordering = ["-submitted_at"]


class SavedPost(models.Model):
    id = fields.IntField(pk=True)
    user = fields.ForeignKeyField("models.User", related_name="saved_posts", on_delete=fields.CASCADE)
    post = fields.ForeignKeyField("models.Post", related_name="saved_by_users", on_delete=fields.CASCADE)
    saved_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "save_post"
        unique_together = (("user", "post"),)
        ordering = ["-saved_at"]


class CancellationRequest(models.Model):
    id = fields.IntField(pk=True)
    va = fields.ForeignKeyField("models.User", related_name="cancellation_requests", on_delete=fields.CASCADE)
    post = fields.ForeignKeyField("models.Post", related_name="cancellation_requests", on_delete=fields.CASCADE)
    reason = fields.CharField(max_length=255, null=True)
    additional_details = fields.TextField(null=True)
    canceled_at = fields.DatetimeField(null=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "cancelation_request"
        ordering = ["-created_at"]
