# Video Database API

REST API сервис для работы с базой данных видео. Сервис реализован на **FastAPI** и предоставляет CRUD для видео с фильтрацией по статусу, камере, локации и времени.

---

## Технологии

- Python 3.11
- FastAPI
- Pydantic + SQLAlchemy
- PostgreSQL (Docker)
- Docker + Docker Compose
- Alembic для миграций

---

## Функциональность

### Эндпоинты

| Метод | Путь | Описание |
|-------|------|----------|
| `POST /videos` | Добавление нового видео |
| `GET /videos` | Получение списка видео с фильтрацией по: `status`, `camera_number`, `location`, `start_time_from`, `start_time_to` |
| `GET /videos/{id}` | Получение видео по ID |
| `PATCH /videos/{id}/status` | Обновление статуса видео (`new`, `transcoded`, `recognized`) |

---

### Модель видео

| Поле | Тип | Описание |
|------|-----|----------|
| `id` | int | Уникальный идентификатор |
| `video_path` | str | Путь до видеофайла |
| `start_time` | datetime | Время начала записи |
| `duration` | int | Длительность видео в секундах |
| `camera_number` | int | Номер камеры |
| `location` | str | Локация камеры |
| `status` | str | Статус видео (`new`, `transcoded`, `recognized`) |
| `created_at` | datetime | Время создания записи |

---



## Развёртывание проекта

### 1. Клонирование репозитория
```bash
git clone https://github.com/cenat47/video_db_api.git
cd video-db-api
```
2. Настройка переменных окружения
Скопируйте шаблон .env.example в .env и при необходимости измените значения:

```bash
cp .env.example .env
```
Пример содержимого .env:

MODE=PRODUCTION 

DB_HOST=localhost 

DB_PORT=5432 

DB_USER=user 

DB_PASS=pass 

DB_NAME=video_db 
 

3. Сборка и запуск контейнеров
Используем Docker Compose для поднятия всех сервисов:

```bash

docker-compose up --build
```
Контейнеры:

PostgreSQL (postgres)

FastAPI приложение (app) — автоматически выполняет миграции при старте.

Все зависимости и окружение настраиваются через .env.

4. Проверка работы
API доступно на http://localhost:8000

Swagger документация: http://localhost:8000/docs

5. Остановка и удаление контейнеров
Остановить контейнеры:

```bash
docker-compose down
```
Удалить контейнеры и volumes с данными:

```bash
docker-compose down -v
```