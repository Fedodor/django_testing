# Django Testing · YaNews и YaNote

[![Checks](https://github.com/Fedodor/django_testing/actions/workflows/checks.yml/badge.svg)](https://github.com/Fedodor/django_testing/actions/workflows/checks.yml)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0B7285?style=flat-square&logo=pytest&logoColor=white)
![unittest](https://img.shields.io/badge/unittest-475569?style=flat-square)

В двух учебных приложениях проверяю маршруты, содержимое страниц и права пользователей разными средствами.

| Приложение | Инструменты | Что проверить |
| --- | --- | --- |
| [YaNews](ya_news/news/pytest_tests) | pytest, pytest-django | Сортировка новостей и комментариев, публикация и редактирование |
| [YaNote](ya_note/notes/tests) | Django TestCase, unittest | Доступ автора к заметкам, валидация форм и перенаправления |

## Запуск всех проверок

Нужны Python 3.12 и Bash. Скрипт последовательно запускает flake8, проверку структуры и оба набора тестов.

```bash
git clone https://github.com/Fedodor/django_testing.git
cd django_testing
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes -r requirements.txt
bash run_tests.sh
```

## Отдельные наборы

Из корня репозитория запусти нужную команду в активированном окружении.

```bash
(cd ya_news && python -m pytest)
(cd ya_note && python manage.py test notes)
```

## Настройки и зависимости

По умолчанию отладка выключена, разрешены только локальные адреса. Для локальной разработки можно задать `DJANGO_DEBUG=1`. Допустимые хосты перечисли в `DJANGO_ALLOWED_HOSTS` через запятую.

Без `DJANGO_SECRET_KEY` каждый процесс генерирует случайный ключ. При перезапуске старые сессии перестанут работать. Для постоянного окружения сгенерируй отдельный ключ для каждого приложения и сохрани его в хранилище секретов. Если использовался ключ из старой версии кода, замени его.

```bash
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
```

Прямые зависимости перечислены в `requirements.in`. Чтобы обновить зафиксированные версии и хеши, выполни команды из корня проекта с установленным [uv](https://docs.astral.sh/uv/).

```bash
uv pip compile --upgrade --python-version 3.12 --universal --generate-hashes requirements.in -o requirements.txt
uvx pip-audit --strict --disable-pip --require-hashes -r requirements.txt
```

[Исходное задание](ASSIGNMENT.md) · [YaNews отдельно](https://github.com/Fedodor/ya_news) · [YaNote отдельно](https://github.com/Fedodor/ya_note)
