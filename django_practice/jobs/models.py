from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=255)

    status = models.JSONField(default=list)

    category = models.JSONField(default=list)

    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    start_date = models.DateField()
    end_date = models.DateField()

    description = models.TextField()

    profile_picture = models.ImageField(
        upload_to="jobs/",
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
