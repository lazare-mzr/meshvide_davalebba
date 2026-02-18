from django.db import models
from django.utils import timezone
from datetime import timedelta


class PostManager(models.Manager):

    def published(self):
        return self.filter(is_published=True)

    def recent(self):
        return self.filter(created_at__gte=timezone.now() - timedelta(days=7))

    def with_comments(self):
        return self.annotate(c=models.Count("comments")).filter(c__gt=0)


class CommentManager(models.Manager):

    def for_post(self, post):
        return self.filter(
            content_type__model="post",
            object_id=post.id
        )

    def recent(self):
        return self.filter(
            created_at__gte=timezone.now() - timedelta(hours=24)
        )
