from tortoise import fields, models


class Message(models.Model):
    id = fields.IntField(pk=True)
    from_user = fields.ForeignKeyField("models.User", related_name="sent_messages", on_delete=fields.CASCADE)
    from_name = fields.CharField(max_length=255, null=True)
    to_user = fields.ForeignKeyField("models.User", related_name="received_messages", on_delete=fields.CASCADE)
    to_name = fields.CharField(max_length=255, null=True)
    text = fields.TextField(null=True)
    media_type = fields.CharField(max_length=100, null=True)
    media_url = fields.CharField(max_length=500, null=True)
    is_read = fields.BooleanField(default=False)
    is_delivered = fields.BooleanField(default=False)
    is_deleted = fields.BooleanField(default=False)
    edited_at = fields.DatetimeField(null=True)
    reactions = fields.JSONField(default=list)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "Messages"
        ordering = ["-created_at"]


class ChatSession(models.Model):
    id = fields.IntField(pk=True)
    user1 = fields.ForeignKeyField("models.User", related_name="chat_sessions_started", on_delete=fields.CASCADE)
    user2 = fields.ForeignKeyField("models.User", related_name="chat_sessions_joined", on_delete=fields.CASCADE)
    is_active = fields.BooleanField(default=True)
    last_message_at = fields.DatetimeField(null=True)
    ended_at = fields.DatetimeField(null=True)
    updated_at = fields.DatetimeField(auto_now=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "chat_session"
        ordering = ["-updated_at"]


class Notification(models.Model):
    id = fields.IntField(pk=True)
    user = fields.ForeignKeyField("models.User", related_name="notifications", on_delete=fields.CASCADE)
    title = fields.CharField(max_length=255, null=True)
    body = fields.TextField(null=True)
    is_read = fields.BooleanField(default=False)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "notifications"
        ordering = ["-created_at"]
