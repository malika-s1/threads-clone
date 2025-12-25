import os
import django
import random
from faker import Faker
from datetime import datetime, timedelta

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "threads_project.settings")
django.setup()

from django.contrib.auth import get_user_model
from core.models import Thread, Like, Comment, Repost

User = get_user_model()
fake = Faker(["ru_RU"])

def create_users(count=20):
    print("Создаем пользователей...")
    users = []
    for i in range(count):
        username = fake.user_name() + str(random.randint(1, 999))
        email = f"{username}@example.com"
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password="password123",
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            bio=fake.text(max_nb_chars=200),
            location=fake.city(),
        )
        users.append(user)
        print(f"Создан пользователь: {user.username}")
    return users

def create_threads(users, count=100):
    print("Создаем посты...")
    threads = []
    for i in range(count):
        author = random.choice(users)
        created_at = fake.date_time_between(
            start_date="-30d",
            end_date="now",
            tzinfo=None
        )
        
        thread = Thread.objects.create(
            author=author,
            content=fake.text(max_nb_chars=random.randint(50, 400)),
            created_at=created_at,
        )
        threads.append(thread)
        
        if i % 10 == 0:
            print(f"Создано постов: {i+1}/{count}")
    
    return threads

def create_interactions(users, threads):
    print("Создаем взаимодействия...")
    
    # Лайки
    print("Лайки...")
    for thread in threads:
        likers = random.sample(users, random.randint(0, min(10, len(users))))
        for user in likers:
            Like.objects.get_or_create(user=user, thread=thread)
    
    # Комментарии
    print("Комментарии...")
    for thread in random.sample(threads, len(threads) // 2):
        for _ in range(random.randint(0, 5)):
            Comment.objects.create(
                thread=thread,
                author=random.choice(users),
                content=fake.text(max_nb_chars=random.randint(20, 200)),
                created_at=fake.date_time_between(
                    start_date=thread.created_at,
                    end_date="now",
                    tzinfo=None
                )
            )
    
    # Репосты
    print("Репосты...")
    for thread in random.sample(threads, len(threads) // 3):
        reposters = random.sample(users, random.randint(0, min(5, len(users))))
        for user in reposters:
            Repost.objects.get_or_create(user=user, thread=thread)
    
    # Подписки
    print("Подписки...")
    for user in users:
        followings = random.sample(
            [u for u in users if u != user], 
            random.randint(0, min(5, len(users)-1))
        )
        user.following.set(followings)

def main():
    print("Очистка базы данных...")
    
    # Удаляем только данные, не таблицы
    Like.objects.all().delete()
    Comment.objects.all().delete()
    Repost.objects.all().delete()
    Thread.objects.all().delete()
    
    # Оставляем суперпользователя
    User.objects.exclude(is_superuser=True).delete()
    
    print("Создание данных...")
    
    # Создаем обычных пользователей
    users = create_users(15)
    
    # Создаем посты
    threads = create_threads(users, 50)
    
    # Создаем взаимодействия
    create_interactions(users, threads)
    
    print(f"\nГотово!")
    print(f"Создано: {len(users)} пользователей")
    print(f"Создано: {len(threads)} постов")
    print(f"Создано: {Like.objects.count()} лайков")
    print(f"Создано: {Comment.objects.count()} комментариев")
    print(f"Создано: {Repost.objects.count()} репостов")
    
    print("\nТестовые пользователи (пароль: password123):")
    for user in users[:5]:
        print(f"  {user.username} - {user.email}")

if __name__ == "__main__":
    main()
