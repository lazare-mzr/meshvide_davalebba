from django.db import models
from django.contrib.contenttypes.fields import GenericRelation, GenericForeignKey
from django.contrib.contenttypes.models import ContentType

from .managers import PostManager, CommentManager
#მას ცოტა ჩატი მოვიხმარე:) ოღონდ დარწმუნეული არ ვარ რომ პირობა ყველასი ზუსტად გავიგე

class Author(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    bio = models.TextField()

    images = GenericRelation("Image")

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)

    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="posts")

    comments = GenericRelation("Comment")
    images = GenericRelation("Image")

    objects = PostManager()

    def __str__(self):
        return self.title


class Comment(models.Model):
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey()

    objects = CommentManager()


class Image(models.Model):
    url = models.URLField()
    description = models.CharField(max_length=255)

    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey()
