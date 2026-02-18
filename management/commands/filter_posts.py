from django.core.management.base import BaseCommand
from django.db.models import Count
from blog.models import Post


class Command(BaseCommand):
    def handle(self, *args, **kwargs):

        q1 = Post.objects.annotate(c=Count("comments")).filter(c__gt=5)
        print(q1.query)

        q2 = Post.objects.filter(author__name__icontains="john")
        print(q2.query)

        q3 = Post.objects.published().filter(images__isnull=False).distinct()
        print(q3.query)
