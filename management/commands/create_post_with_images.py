from django.core.management.base import BaseCommand
from django.db import transaction
from blog.models import Post, Image, Comment, Author


class Command(BaseCommand):

    @transaction.atomic
    def handle(self, *args, **kwargs):
        author = Author.objects.first()

        post = Post.objects.create(
            title="Transactional post",
            content="text",
            author=author,
            is_published=True
        )

        for _ in range(3):
            Image.objects.create(
                url="https://picsum.photos/200",
                description="img",
                content_object=post
            )

        for _ in range(2):
            Comment.objects.create(
                text="comment",
                content_object=post
            )

        print("Transaction success")
