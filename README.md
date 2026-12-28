# Django Testing · YaNews и YaNote

[![Checks](https://github.com/Fedodor/django_testing/actions/workflows/checks.yml/badge.svg)](https://github.com/Fedodor/django_testing/actions/workflows/checks.yml)

В двух учебных приложениях проверяю маршруты, содержимое страниц и права пользователей разными средствами.

| Приложение | Инструменты | Что проверить |
| --- | --- | --- |
| [YaNews](ya_news/news/pytest_tests) | pytest, pytest-django | Сортировка новостей и комментариев, публикация и редактирование |
| [YaNote](ya_note/notes/tests) | Django TestCase, unittest | Доступ автора к заметкам, валидация форм и перенаправления |

## Запуск всех проверок

Нужны Python 3.10 и Bash. Скрипт последовательно запускает flake8, проверку структуры и оба набора тестов.

```bash
git clone https://github.com/Fedodor/django_testing.git
cd django_testing
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash run_tests.sh
```

## Отдельные наборы

Из корня репозитория запусти нужную команду в активированном окружении.

```bash
(cd ya_news && python -m pytest)
(cd ya_note && python manage.py test notes)
```

[Исходное задание](ASSIGNMENT.md) · [YaNews отдельно](https://github.com/Fedodor/ya_news) · [YaNote отдельно](https://github.com/Fedodor/ya_note)
