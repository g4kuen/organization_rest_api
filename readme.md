# REST API для справочника организаций

## Описание проекта

Проект реализует REST API для справочника **Организаций**, **Зданий** и **Видов деятельности**.
Сервис позволяет:

* Получать список всех организаций в конкретном здании
* Получать список организаций по виду деятельности (с поддержкой вложенности до 3 уровней)
* Находить организации по координатам (радиус или прямоугольная область)
* Получать информацию об организации по ID
* Искать организации по названию
* Просматривать список всех зданий

Проект построен на стеке **FastAPI + Pydantic + SQLAlchemy + Alembic**, с контейнеризацией через Docker.
Документация API доступна через **Swagger UI**.

---

## Запуск проекта

### 1. Клонируем репозиторий

```bash
git clone https://github.com/g4kuen/organization_rest_api
```

### 2. Создаем `.env` файл с переменными окружения

Пример `.env` (ВАЖНО, при изменении этого .env, необходимо будет внести некоторые изменения):

```
DATABASE_URL=postgresql+psycopg2://postgres:1@db:5432/postgres
```

### 3. Запуск через Docker

```bash
docker-compose up --build
```

Проект будет доступен по адресу:

* API: `http://localhost:8000`
* Swagger UI: `http://localhost:8000/docs`

### 4. Тестовые данные

* В базе данных автоматически создаются тестовые организации, здания и виды деятельности. fakedata.py

---

## Примеры использования API

### Получение организаций по зданию

```
GET /organizations/by_building/{building_id}
```

**Пример:**

```
GET /organizations/by_buildingф/1
```

### Получение организаций по виду деятельности

```
GET /organizations/by_activity/{activity_id}
```

### Получение организаций по координатам

```
GET /organizations/by_location?lat=55.75&lon=37.62&radius=2
```

Или через bounding box:

```
GET /organizations/by_location?min_lat=55.7&max_lat=55.8&min_lon=37.6&max_lon=37.7
```

### Получение информации об организации по ID

```
GET /organizations/{organization_id}
```

### Поиск организаций по виду деятельности

```
GET /organizations/search/by_activity/{activity_name}
```

### Поиск организаций по названию

```
GET /organizations/search/by_name?name=Рога
```

---

## Стек технологий

* Python 3.11+
* FastAPI
* Pydantic
* SQLAlchemy
* Alembic
* PostgreSQL (psycopg2)
* Docker & Docker Compose
