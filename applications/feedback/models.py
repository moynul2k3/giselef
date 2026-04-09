from tortoise import fields, models


class ReviewAndRating(models.Model):
    id = fields.IntField(pk=True)
    reviewee = fields.ForeignKeyField("models.User", related_name="received_ratings", on_delete=fields.CASCADE)
    reviewer = fields.ForeignKeyField("models.User", related_name="given_ratings", on_delete=fields.CASCADE)
    review = fields.TextField(null=True)
    ratings = fields.FloatField()
    updated_at = fields.DatetimeField(auto_now=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "review_and_ratings"
        ordering = ["-created_at"]
