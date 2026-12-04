# Foodgram — Сайт для публикации рецептов

Foodgram — веб-сайт, в котором пользователи могут публиковать рецепты, просматривать рецепты других авторов, добавлять рецепты в избранное и список покупок.

## Возможности

- Регистрация и авторизация пользователей
- Добавление, редактирование и удаление своих рецептов
- Добавление рецептов в избранное
- возможность сохранять и скачивать список покупок
- Подписка на пользователей
- Возможность делиться ссылками на рецепты
- Фильтрация по тегам

## Автор

Мария Фофанова 
https://github.com/fofanovamaru

## Технологический стек

- Python
- Django
- Django REST Framework
- PostgreSQL
- React
- Nginx
- Docker и Docker Compose
- Gunicorn

## Запуск проекта локально через Docker

### 1. Клонирование репозитория

```
git clone https://github.com/fofanovamaru/foodgram.git
cd foodgram
```

### 2. Подготовка переменных окружения

В папке `infra` создайте файл `.env`:

```
cd infra
touch .env
```

Заполните его следующими переменными:

```dotenv
POSTGRES_DB=foodgram
POSTGRES_USER=foodgram
POSTGRES_PASSWORD=foodgram
DB_HOST=db
DB_PORT=5432

SECRET_KEY=your_secret_key
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 3. Запуск контейнеров

Находясь в папке `infra`, выполните:

```
docker compose up -d --build
```

### 4. Выполнение миграций

Миграции выполняются автоматически при запуске backend-контейнера.


### 5. Импорт ингредиентов

Для загрузки списка ингредиентов выполните:

```
docker compose exec backend python manage.py import_ingredients
```

### 6. Создание администратора

```
docker compose exec backend python manage.py createsuperuser
```

## Доступ к приложению

После запуска контейнеров:

- Фронтенд: http://localhost
- Административная панель: http://localhost/admin/
- Документация API: http://localhost/api/docs/

## Развёрнутый проект

- Сайт: http://51.250.3.123
- Документация API: http://51.250.3.123/api/docs/
- Административная панель: http://51.250.3.123/admin/

## Администратор

Email администратора: zagaynova.mm@yandex.ru
