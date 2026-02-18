from django.core.management.base import BaseCommand
from django.db import connection
import time
from blog.models import Post, Comment
from django.utils import timezone
from datetime import timedelta


class Command(BaseCommand):
    def handle(self, *args, **kwargs):

        start = time.time()
        Post.objects.bulk_create([
            Post(title=f"title {i}", content="text")
            for i in range(100)
        ])
        print("Bulk create:", time.time() - start)

        connection.queries_log.clear()
        for p in Post.objects.all():
            _ = p.author
        print("Without select_related:", len(connection.queries))

        connection.queries_log.clear()
        for p in Post.objects.select_related("author"):
            _ = p.author
        print("With select_related:", len(connection.queries))

        Post.objects.filter(is_published=False).update(is_published=True)

        posts = list(Post.objects.all()[:50])
        for p in posts:
            p.title += " updated"
        Post.objects.bulk_update(posts, ["title"])

        Comment.objects.filter(
            created_at__lte=timezone.now() - timedelta(days=30)
        ).delete()
