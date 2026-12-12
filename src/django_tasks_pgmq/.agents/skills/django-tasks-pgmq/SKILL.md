---
name: django-tasks-pgmq
description: Official django-tasks-pgmq usage guidance. Use when integrating or troubleshooting django-tasks-pgmq in a Django project, including its requirements (django-tasks, PostgreSQL with the PGMQ extension), installation, and the state of its task backend.
---

# django-tasks-pgmq

Official django-tasks-pgmq skill for using the library's current APIs and
conventions in Django projects.

Use this skill when changing a Django application where `django-tasks-pgmq` is
already installed. It describes consumer-side integration and usage; do not
modify the django-tasks-pgmq library itself unless the user asks to change the
library.

## Quick Reference

- django-tasks-pgmq is meant to be a [django-tasks](https://github.com/RealOrangeOne/django-tasks)
  backend that stores tasks in PostgreSQL queues managed by the
  [PGMQ](https://github.com/pgmq/pgmq) extension.
- The current version is an alpha with no public API: the `django_tasks_pgmq`
  package does not provide a task backend yet; see
  [Current state](#current-state).
- It needs Python 3.12+, Django 6.0+, `django-tasks` and the `pgmq` client,
  which are installed with the package, and a PostgreSQL database with the
  PGMQ extension; see [Requirements](#requirements).

## Current state

The `django_tasks_pgmq` package contains only its module docstring: there is no
backend class, function, setting, model, or management command to use yet.

- Do not point a `TASKS` backend at `django_tasks_pgmq` (for example
  `"BACKEND": "django_tasks_pgmq.PGMQBackend"`): the class does not exist, so
  loading the backend fails.
- Until the backend exists, keep the project's current task backend, such as
  one shipped with `django-tasks` (`django_tasks.backends.immediate.ImmediateBackend`
  or `django_tasks.backends.dummy.DummyBackend`), and follow the `django-tasks`
  documentation for it.
- Check the installed version (`pip show django-tasks-pgmq`) and this skill
  again after upgrading: they are updated together when the backend lands.

## Requirements

- Python 3.12 or newer, and Django 6.0 or newer (6.0 and 6.1 are tested).
- `django-tasks` and `pgmq`, the Python client for PGMQ, declared as
  dependencies of the package.
- A PostgreSQL database with the PGMQ extension available. The
  `ghcr.io/pgmq/pg18-pgmq` image provides one for development.

## Pitfalls

- Do not write a PGMQ backend inside the project, or open psycopg connections
  and create PGMQ queues by hand, to work around the missing backend unless the
  user asks for it.
- Do not add `DJANGO_TASKS_PGMQ_*` or other custom settings: the package reads
  no settings.
