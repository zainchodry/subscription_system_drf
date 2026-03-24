from django.db import models
from django.conf import settings

# 🔹 Genre
class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# 🔹 Content (Movie / Series)
class Content(models.Model):
    CONTENT_TYPE = (
        ('movie', 'Movie'),
        ('series', 'Series'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    content_type = models.CharField(max_length=10, choices=CONTENT_TYPE)

    genres = models.ManyToManyField(Genre, related_name='contents')

    release_date = models.DateField()
    is_kid_friendly = models.BooleanField(default=False)

    thumbnail = models.URLField()
    video_url = models.URLField(blank=True, null=True)  # for movies

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# 🔹 Episode (only for series)
class Episode(models.Model):
    content = models.ForeignKey(Content, on_delete=models.CASCADE, related_name='episodes')

    title = models.CharField(max_length=255)
    episode_number = models.IntegerField()
    season_number = models.IntegerField()

    video_url = models.URLField()
    duration = models.IntegerField(help_text="Duration in minutes")

    def __str__(self):
        return f"{self.content.title} - S{self.season_number}E{self.episode_number}"