from django.db import models
from django.conf import settings
from django.urls import reverse
import uuid

class Thread(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="threads")
    content = models.TextField(max_length=500, verbose_name="Содержание")
    image = models.ImageField(upload_to="posts/", blank=True, null=True, verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Для репостов
    is_repost = models.BooleanField(default=False)
    original_thread = models.ForeignKey("self", on_delete=models.SET_NULL, null=True, blank=True, related_name="reposts")
    
    # Для ответов
    is_reply = models.BooleanField(default=False)
    parent_thread = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True, related_name="replies")
    
    class Meta:
        ordering = ["-created_at"]
    
    def __str__(self):
        return f"{self.author.username}: {self.content[:50]}"
    
    def get_absolute_url(self):
        return reverse("thread_detail", kwargs={"pk": self.pk})
    
    def get_like_count(self):
        return self.likes.count()
    
    def get_reply_count(self):
        return self.replies.count()
    
    def get_repost_count(self):
        return self.reposts.count()
    
    def get_comment_count(self):
        return self.comments.count()

class Like(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="likes")
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name="likes")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ["user", "thread"]
    
    def __str__(self):
        return f"{self.user.username} liked {self.thread.id}"

class Comment(models.Model):
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField(max_length=300, verbose_name="Комментарий")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ["-created_at"]
    
    def __str__(self):
        return f"{self.author.username}: {self.content[:50]}"

class Repost(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reposts")
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name="reposts_m2m")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ["user", "thread"]
    
    def __str__(self):
        return f"{self.user.username} reposted {self.thread.id}"
