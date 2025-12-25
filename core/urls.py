from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("explore/", views.explore, name="explore"),
    
    # Посты
    path("thread/create/", views.create_thread, name="create_thread"),
    path("thread/<uuid:pk>/", views.thread_detail, name="thread_detail"),
    path("thread/<uuid:pk>/edit/", views.edit_thread, name="edit_thread"),
    path("thread/<uuid:pk>/delete/", views.delete_thread, name="delete_thread"),
    
    # Взаимодействия
    path("like/<uuid:pk>/", views.like_thread, name="like_thread"),
    path("thread/<uuid:pk>/comment/", views.add_comment, name="add_comment"),
    path("repost/<uuid:pk>/", views.repost_thread, name="repost_thread"),
    
    # Профили
    path("profile/<str:username>/", views.profile, name="profile"),
    path("follow/<str:username>/", views.follow_user, name="follow_user"),
]
