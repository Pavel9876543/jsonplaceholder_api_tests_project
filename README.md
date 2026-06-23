# JSONPlaceholder Pytest API Tests

## Описание проекта

Проект содержит набор автоматизированных API-тестов на Python для проверки
базовых REST-операций `GET`, `POST`, `PUT` и `DELETE` на эндпоинте `/posts`
публичного API [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

Тесты написаны с использованием `pytest` и библиотеки `requests`.

Важно: JSONPlaceholder является fake REST API. Запросы `POST`, `PUT` и `DELETE`
возвращают успешные ответы, но фактически не изменяют данные на сервере.
Поэтому тесты проверяют только ответ API, а не последующее сохранение данных.

## Структура проекта

```text
project/
│
├── tests/
│   ├── __init__.py
│   ├── test_posts.py      # Тесты для эндпоинта /posts
│   └── conftest.py        # Общие фикстуры и настройки pytest
├── requirements.txt       # Зависимости проекта
├── README.md              # Описание и инструкции
└── .gitignore             # Игнорируемые файлы и директории
```

## Назначение файлов

- `tests/test_posts.py` — тесты для проверки операций с постами:
  - получение списка постов;
  - получение поста по ID;
  - создание поста;
  - обновление поста;
  - удаление поста;
  - негативный сценарий для несуществующего ресурса.
- `tests/conftest.py` — фикстуры:
  - `http_session` — единая `requests.Session` на всю тестовую сессию;
  - `base_url` — базовый URL API;
  - `request_timeout` — таймаут HTTP-запросов.
- `requirements.txt` — список зависимостей с версиями.
- `.gitignore` — исключения для кэша Python, pytest и виртуального окружения.

## Установка

1. Клонируйте или скачайте проект.
2. Перейдите в директорию проекта:

```bash
cd project
```

3. Создайте виртуальное окружение:

```bash
python -m venv .venv
```

4. Активируйте виртуальное окружение.

Для macOS/Linux:

```bash
source .venv/bin/activate
```

Для Windows:

```bash
.venv\Scripts\activate
```

5. Установите зависимости:

```bash
pip install -r requirements.txt
```

## Запуск тестов

Запуск всех тестов:

```bash
pytest tests/ -v
```

## Пример ожидаемого вывода

```text
============================= test session starts =============================
platform linux -- Python 3.12.x, pytest-8.3.3
collected 12 items

tests/test_posts.py::TestPosts::test_get_posts_list PASSED               [  8%]
tests/test_posts.py::TestPosts::test_get_post_by_id[1-1-sunt...] PASSED  [ 16%]
tests/test_posts.py::TestPosts::test_get_post_by_id[2-1-qui...] PASSED   [ 25%]
tests/test_posts.py::TestPosts::test_get_post_by_id[10-1-optio...] PASSED [ 33%]
tests/test_posts.py::TestPosts::test_create_post[payload0] PASSED        [ 41%]
tests/test_posts.py::TestPosts::test_create_post[payload1] PASSED        [ 50%]
tests/test_posts.py::TestPosts::test_update_post[1-payload0] PASSED      [ 58%]
tests/test_posts.py::TestPosts::test_update_post[5-payload1] PASSED      [ 66%]
tests/test_posts.py::TestPosts::test_delete_post[1] PASSED               [ 75%]
tests/test_posts.py::TestPosts::test_delete_post[10] PASSED              [ 83%]
tests/test_posts.py::TestPosts::test_delete_post[100] PASSED             [ 91%]
tests/test_posts.py::TestPosts::test_get_nonexistent_post[999999] PASSED [100%]

============================== 12 passed in 2.10s =============================
```

Количество тестов в выводе может отличаться, если изменить параметризацию.
