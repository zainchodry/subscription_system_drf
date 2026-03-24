from django.db import models
from django.conf import settings
from content.models import Content

User = settings.AUTH_USER_MODEL


class ContentInteraction(models.Model):
    LIKE = 'like'
    DISLIKE = 'dislike'

    CHOICES = (
        (LIKE, 'Like'),
        (DISLIKE, 'Dislike'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.ForeignKey(Content, on_delete=models.CASCADE, related_name='interactions')

    action = models.CharField(max_length=10, choices=CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'content']

    def __str__(self):
        return f"{self.user} - {self.content} - {self.action}"