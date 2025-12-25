from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    bio = models.TextField(max_length=500, blank=True, verbose_name="О себе")
    profile_picture = models.ImageField(upload_to="avatars/", blank=True, null=True, verbose_name="Аватар")
    website = models.URLField(blank=True, verbose_name="Веб-сайт")
    location = models.CharField(max_length=100, blank=True, verbose_name="Местоположение")
    birth_date = models.DateField(null=True, blank=True, verbose_name="Дата рождения")
    
    # Подписки
    following = models.ManyToManyField("self", symmetrical=False, blank=True, related_name="followers")
    
    def __str__(self):
        return self.username
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username
    
    def get_following_count(self):
        return self.following.count()
    
    def get_followers_count(self):
        return self.followers.count()
