# ADWatch Backend

Production-ready Django + DRF backend for Active Directory reporting with snapshot-based collections.

## Setup

1. Create a virtual environment and install dependencies.
2. Copy `.env.example` to `.env` and update values.
3. Ensure PostgreSQL and Redis are running.
4. Run migrations.

```bash
python manage.py migrate
```

4. Start the API server.

```bash
python manage.py runserver
```

## Environment Variables

Required values in `.env`:

- `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`
- `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
- `LDAP_SERVER_URI`, `LDAP_BIND_DN`, `LDAP_BIND_PASSWORD`, `LDAP_BASE_DN`
- `LDAP_USE_SSL`, `LDAP_STARTTLS`, `LDAP_PAGE_SIZE`, `LDAP_CONNECT_TIMEOUT`
- `CELERY_BROKER_URL`, `CELERY_RESULT_BACKEND`

## Celery

Start Redis, then run a Celery worker:

```bash
celery -A adwatch_backend worker -l info
```

Optional (if adding scheduled tasks later):

```bash
celery -A adwatch_backend beat -l info
```

## Snapshot Collection

Trigger a snapshot collection:

```http
POST /api/collect/snapshot/run/
```

Payload example:

```json
{
	"domain_name": "mmcy.local",
	"notes": "Weekly snapshot"
}
```

## Audit Diff

Trigger a diff between two snapshots:

```http
GET /api/audit/diff/?from=<id>&to=<id>
```

## API Docs

OpenAPI schema and Swagger UI:

- `/api/schema/`
- `/api/docs/`

## Notes

- LDAP collection uses `ldap3` directly from Django.
- GPO parsing is minimal; see TODOs in the collector. Pure LDAP does not expose full policy settings without SYSVOL parsing.
