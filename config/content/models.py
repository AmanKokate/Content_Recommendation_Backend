from django.db import models

class Content(models.Model):

    CATEGORY_CHOICES = (
        ("sports", "Sports"),
        ("news", "News"),
        ("tech", "Technology"),
        ("entertainment", "Entertainment"),
    )

    title = models. CharField(max_length=255)
    category = models.CharField(
        max_length = 100,
        choices = CATEGORY_CHOICES
    )
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title

        