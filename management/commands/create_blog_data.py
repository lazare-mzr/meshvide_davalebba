from django.core.management.base import BaseCommand
from faker import Faker
import random

from blog.models import Author, Post, Comment, Image


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        fake = Faker()

        authors = [
            Author.objects.create(
                name=fake.name(),
                email=fake.email(),
                bio=fake.text()
            )
            for _ in range(5)
        ]

        posts = []
        for _ in range(20):
            post = Post.objects.create(
                title=fake.sentence(),
                content=fake.text(),
                author=random.choice(authors),
                is_published=random.choice([True, False])
            )
            posts.append(post)

        for post in posts:
            for _ in range(random.randint(2, 3)):
                Image.objects.create(
                    url=fake.image_url(),
                    description="img",
                    content_object=post
                )

        for _ in range(50):
            Comment.objects.create(
                text=fake.sentence(),
                content_object=random.choice(posts)
            )

        self.stdout.write("Blog data created")
