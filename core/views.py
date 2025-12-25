from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.db.models import Count
from .models import Thread, Like, Comment, Repost
from users.models import CustomUser
import json

def home(request):
    threads = Thread.objects.filter(is_reply=False).order_by("-created_at")[:20]
    return render(request, "core/home.html", {"threads": threads})

@login_required
def create_thread(request):
    if request.method == "POST":
        content = request.POST.get("content")
        image = request.FILES.get("image")
        
        if content:
            thread = Thread.objects.create(
                author=request.user,
                content=content,
                image=image
            )
            messages.success(request, "Пост опубликован!")
    
    return redirect("home")

def thread_detail(request, pk):
    thread = get_object_or_404(Thread, pk=pk)
    comments = thread.comments.all().order_by("-created_at")
    
    # Проверяем лайкнул ли пользователь
    is_liked = False
    if request.user.is_authenticated:
        is_liked = thread.likes.filter(user=request.user).exists()
    
    return render(request, "core/thread_detail.html", {
        "thread": thread,
        "comments": comments,
        "is_liked": is_liked
    })

@login_required
def edit_thread(request, pk):
    thread = get_object_or_404(Thread, pk=pk, author=request.user)
    
    if request.method == "POST":
        thread.content = request.POST.get("content")
        if "image-clear" in request.POST:
            thread.image = None
        elif request.FILES.get("image"):
            thread.image = request.FILES["image"]
        thread.save()
        messages.success(request, "Пост обновлен!")
        return redirect("thread_detail", pk=thread.pk)
    
    return render(request, "core/edit_thread.html", {"thread": thread})

@login_required
def delete_thread(request, pk):
    thread = get_object_or_404(Thread, pk=pk, author=request.user)
    
    if request.method == "POST":
        thread.delete()
        messages.success(request, "Пост удален!")
        return redirect("home")
    
    return render(request, "core/delete_thread.html", {"thread": thread})

@login_required
@require_POST
@csrf_exempt
def like_thread(request, pk):
    try:
        thread = get_object_or_404(Thread, pk=pk)
        user = request.user
        
        like, created = Like.objects.get_or_create(
            user=user,
            thread=thread
        )
        
        if created:
            return JsonResponse({
                "status": "liked", 
                "count": thread.likes.count(),
                "is_liked": True
            })
        else:
            like.delete()
            return JsonResponse({
                "status": "unliked", 
                "count": thread.likes.count(),
                "is_liked": False
            })
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

@login_required
def add_comment(request, pk):
    thread = get_object_or_404(Thread, pk=pk)
    
    if request.method == "POST":
        content = request.POST.get("content")
        if content:
            Comment.objects.create(
                thread=thread,
                author=request.user,
                content=content
            )
            messages.success(request, "Комментарий добавлен!")
    
    return redirect("thread_detail", pk=pk)

@login_required
@require_POST
@csrf_exempt
def repost_thread(request, pk):
    try:
        thread = get_object_or_404(Thread, pk=pk)
        user = request.user
        
        repost, created = Repost.objects.get_or_create(
            user=user,
            thread=thread
        )
        
        if created:
            return JsonResponse({
                "status": "reposted", 
                "count": thread.reposts_m2m.count(),
                "is_reposted": True
            })
        else:
            repost.delete()
            return JsonResponse({
                "status": "unreposted", 
                "count": thread.reposts_m2m.count(),
                "is_reposted": False
            })
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)

def explore(request):
    threads = Thread.objects.filter(
        is_reply=False
    ).annotate(
        like_count=Count("likes"),
        comment_count=Count("comments")
    ).order_by("-like_count", "-created_at")[:20]
    
    return render(request, "core/explore.html", {"threads": threads})

def profile(request, username):
    user = get_object_or_404(CustomUser, username=username)
    threads = user.threads.filter(is_reply=False).order_by("-created_at")
    
    is_following = False
    if request.user.is_authenticated:
        is_following = request.user.following.filter(id=user.id).exists()
    
    return render(request, "users/profile.html", {
        "profile_user": user,
        "threads": threads,
        "is_following": is_following
    })

@login_required
@require_POST
@csrf_exempt
def follow_user(request, username):
    try:
        user_to_follow = get_object_or_404(CustomUser, username=username)
        
        if request.user.following.filter(id=user_to_follow.id).exists():
            request.user.following.remove(user_to_follow)
            status = "unfollowed"
            is_following = False
        else:
            request.user.following.add(user_to_follow)
            status = "followed"
            is_following = True
        
        return JsonResponse({
            "status": status,
            "is_following": is_following,
            "followers_count": user_to_follow.followers.count()
        })
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)
