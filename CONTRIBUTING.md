# Contributing to django-tasks-pgmq

## Setup

Install [Hatch](https://hatch.pypa.io/) 1.18 or newer. It manages every environment,
so there is no virtual environment to create or activate.

The tests need a PostgreSQL server with the [PGMQ](https://github.com/pgmq/pgmq)
extension available. CI uses the `ghcr.io/pgmq/pg18-pgmq` image; locally you can run the
same one:

```console
docker run -d --name pgmq -p 5432:5432 -e POSTGRES_PASSWORD=postgres ghcr.io/pgmq/pg18-pgmq:latest
```

The test settings read the connection from the standard `PGHOST`, `PGPORT`, `PGDATABASE`,
`PGUSER` and `PGPASSWORD` variables, defaulting to `postgres:postgres@localhost:5432/postgres`.

Changes must work on every Python and Django version declared in `pyproject.toml`
(currently Python 3.12 to 3.14 and Django 6.0 and 6.1).

## Project structure

- Library code lives in `src/django_tasks_pgmq/`. It is a task backend for
  [django-tasks](https://github.com/RealOrangeOne/django-tasks) that stores tasks in
  PGMQ queues, using the `pgmq` client. The package has no optional extras.
- Tests live in `tests/` and use the Django project in `tests/testapp/` (settings in
  `tests/testapp/settings.py`, run through `manage.py` at the repository root). It
  configures the `default` task backend as `django_tasks_pgmq.PGMQBackend` with the
  `default` queue.

## Checks

CI runs all of these:

```console
hatch test                            # current Python
hatch test tests/<test_file>.py       # a single file
hatch test --all                      # the full Python/Django matrix
hatch check code                      # Ruff lint
hatch check fmt                       # Ruff formatting
hatch check types                     # mypy and Pyrefly, strict mode
```

## Tests

Every behavior change needs tests:

- Group the tests for a class or module in one `Test<Name>` class, with methods named
  `test_<method>_<scenario>`, in the same order as the source file.
- Cover both the synchronous and the asynchronous variant of an API.
- Test against the real PostgreSQL database with the `pgmq` extension, marking the tests
  with `pytest.mark.django_db`; do not mock the database layer.

## Conventions

- Preserve strict typing and the existing type annotations; the package is checked with
  both mypy and Pyrefly.
- Follow the Ruff configuration, including the 120-character line limit and PEP 257
  docstrings.
- The backend implements the `django_tasks.backends.base.BaseTaskBackend` interface.
  Keep synchronous and asynchronous variants of a paired API behaviorally equivalent.
- Get database connections through Django's connection handling; never open raw psycopg
  connections.
- Derive PGMQ queue names from the `QUEUES` option of the backend in `TASKS`.
- Configure the backend only through its `TASKS` entry; do not add other Django settings.

## GitHub Actions

- Every action used in `.github/workflows/` (and local `action.yml` files) is pinned by
  `.github/workflows/actions.lock`, managed by the `gh actions-lock` extension.
- After editing a workflow or `action.yml`, run `gh actions-lock` and commit the lockfile in
  the same change. Never edit `actions.lock` by hand.
- Check with `gh actions-lock --verify` (read-only). If a tag moved upstream, investigate
  before running `gh actions-lock --relock`; never use `--accept-moved` without confirming
  why the commit disappeared.
- New workflows must declare minimal `permissions` and use `persist-credentials: false` on
  `actions/checkout`.

## Documentation

- Update `README.md` when a change affects documented behavior, public APIs,
  configuration, installation, or usage.
- Add user-visible changes to the `[Unreleased]` section of `CHANGELOG.md`.

## Pull requests

Keep them small and focused. Describe what changed and why, how it was tested, and any
breaking changes or actions required from users.

## Issues

Include the django-tasks-pgmq, Python, Django, django-tasks, pgmq (Python client),
PostgreSQL and PGMQ extension versions, steps to reproduce, the expected and observed
behavior, and any traceback. Leave out tokens, credentials, and private data.
