# Q&A API Service

Django REST API для вопросов и ответов с PostgreSQL и Docker.

## Функциональность

- Создание и получение вопросов
- Добавление ответов к вопросам
- Каскадное удаление вопросов с ответами
- Валидация входных данных

## Запуск проекта

### С помощью Docker

```bash
# Сборка и запуск
docker-compose up --build

# Остановка
docker-compose down

# Запуск тестов
docker-compose exec web python manage.py test