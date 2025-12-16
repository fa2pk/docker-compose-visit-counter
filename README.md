# Docker Compose Challenge: Web + DB

Простой сервис-счётчик посещений.  
При каждом GET-запросе на `/` приложение записывает информацию о визите в PostgreSQL и возвращает общее количество посещений.

## Запуск

```bash
cp .env.example .env
docker compose up -d --build
```

## Проверка

```bash
curl http://localhost:8000/
curl http://localhost:8000/
```

Ожидаемый ответ:

`Hello! I have been visited X times`

## Проверка сохранности данных

```bash
docker compose down
docker compose up -d
curl http://localhost:8000/
```

Счётчик **не должен сброситься**, так как данные PostgreSQL хранятся в Docker volume.

> Примечание: команда `docker compose down -v` удаляет volume и приводит к сбросу счётчика.
