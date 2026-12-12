import importlib

import pytest
from django.apps import apps
from django.db import connection


class TestDjangoTasksPgmq:
    def test_import(self) -> None:
        module = importlib.import_module("django_tasks_pgmq")

        assert module.__doc__ == "PGMQ backend for django-tasks."

    def test_app_installed(self) -> None:
        assert apps.is_installed("django_tasks_pgmq")

    @pytest.mark.django_db
    def test_database_pgmq_extension_available(self) -> None:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1 FROM pg_available_extensions WHERE name = %s", ["pgmq"])
            row = cursor.fetchone()

        assert row == (1,)
