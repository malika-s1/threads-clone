# Threads Clone

Полнофункциональный клон Threads на Django с темной темой.

## ✨ Функции

- ✅ Регистрация и авторизация пользователей
- ✅ Создание постов с изображениями
- ✅ Лайки, комментарии, репосты
- ✅ Редактирование и удаление постов
- ✅ Система подписок
- ✅ Рекомендации и лента
- ✅ Темная тема
- ✅ AJAX взаимодействия (лайки без перезагрузки)

## 🚀 Быстрый старт

\\\ash
# Клонирование
git clone https://github.com/YOUR_USERNAME/threads-clone.git
cd threads-clone

# Виртуальное окружение
python -m venv venv
venv\\Scripts\\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Зависимости
pip install -r requirements.txt

# Миграции
python manage.py migrate

# Суперпользователь
python manage.py createsuperuser

# Заполнение тестовыми данными (опционально)
python populate.py

# Запуск
python manage.py runserver
\\\

## 📁 Структура проекта

\\\
threads-clone/
├── core/                 # Основное приложение
│   ├── models.py        # Модели постов, лайков, комментариев
│   ├── views.py         # Контроллеры
│   ├── urls.py          # Маршруты
│   └── forms.py         # Формы
├── users/               # Пользователи
│   ├── models.py        # Модель пользователя
│   └── views.py         # Регистрация и профили
├── templates/           # HTML шаблоны
│   ├── base.html        # Базовый шаблон
│   ├── core/           # Шаблоны ядра
│   └── users/          # Шаблоны пользователей
├── static/              # Статические файлы
├── media/               # Медиа файлы
├── requirements.txt     # Зависимости Python
├── runtime.txt          # Версия Python для хостинга
├── populate.py          # Скрипт тестовых данных
└── manage.py            # Django CLI
\\\

## 🌐 Развертывание на PythonAnywhere

1. Создайте аккаунт на [PythonAnywhere](https://pythonanywhere.com)
2. Создайте новое веб-приложение (Manual configuration, Python 3.10)
3. Клонируйте репозиторий в консоли:
   \\\ash
   git clone https://github.com/YOUR_USERNAME/threads-clone.git
   cd threads-clone
   \\\
4. Настройте виртуальное окружение:
   \\\ash
   python3.10 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   \\\
5. Выполните миграции:
   \\\ash
   python manage.py migrate
   python manage.py collectstatic
   \\\
6. Настройте WSGI файл
7. Укажите пути к статическим файлам
8. Нажмите Reload

## 🛠 Технологии

- **Backend:** Django 4.2
- **Frontend:** Bootstrap 5, jQuery
- **База данных:** SQLite (разработка), PostgreSQL (продакшен)
- **Изображения:** Pillow
- **Статика:** WhiteNoise
- **Стили:** Темная тема Threads

## 🎯 Особенности

- Полноценная система взаимодействий (лайки, репосты, комментарии)
- AJAX запросы для плавного UX
- Адаптивный дизайн
- Система подписок и рекомендаций
- Загрузка изображений
- Редактирование и удаление контента

## 📝 Лицензия

MIT License

## 👩‍💻 Автор

[Ваше Имя](https://github.com/YOUR_USERNAME)

## 🔗 Ссылки

- [Демо на PythonAnywhere](https://YOUR_USERNAME.pythonanywhere.com)
- [Исходный код](https://github.com/YOUR_USERNAME/threads-clone)
- [Отчет о проблемах](https://github.com/YOUR_USERNAME/threads-clone/issues)

