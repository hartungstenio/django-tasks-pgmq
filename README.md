# django-tasks-pgmq

A [django-tasks](https://github.com/RealOrangeOne/django-tasks) backend that stores
tasks in PostgreSQL queues managed by the [PGMQ](https://github.com/pgmq/pgmq)
extension.

## Status

This project is in early alpha and has no public API yet: the `django_tasks_pgmq`
package does not provide a task backend, setting, model, or management command.
Do not point a `TASKS` backend at it; until the backend lands, keep using another
backend, such as one shipped with `django-tasks`.

## Requirements

- Python 3.12 or newer.
- Django 6.0 or newer (6.0 and 6.1 are tested).
- [`django-tasks`](https://pypi.org/project/django-tasks/) and
  [`pgmq`](https://pypi.org/project/pgmq/), the Python client for PGMQ, installed with
  the package.
- A PostgreSQL database with the PGMQ extension available.

## Installation

The package is not published on PyPI yet. Install it from the repository:

```console
pip install "django-tasks-pgmq @ git+https://github.com/hartungstenio/django-tasks-pgmq"
```

## Development

See [CONTRIBUTING.md](CONTRIBUTING.md) for the development setup, the checks CI runs,
and the project conventions.

## License

django-tasks-pgmq is distributed under the terms of the [MIT](LICENSE.txt) license.
