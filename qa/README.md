# Homely — QA portfolio

Homely is a Telegram bot + Telegram Mini App for food ordering. The project contains a FastAPI backend, aiogram bot, SQLAlchemy data layer, Alembic migrations, SQLite storage and Railway deployment.

## QA scope

The QA scope focuses on the highest-risk user and integration flows:

- Telegram Mini App authentication via signed `initData`;
- catalogue: categories and dishes;
- cart operations and price/quantity calculations;
- delivery profile validation;
- checkout and transactional order creation;
- order history and access control;
- admin order status flow and Telegram notifications;
- database migrations and clean-environment deployment;
- smoke/regression checks after Railway deployment.

## Test approach

The project uses a risk-based approach. Authentication, access control, order creation and database migrations have the highest priority because failures can cause data leakage, incorrect orders or complete service unavailability.

Artifacts in this folder:

- `checklist.md` — regression/smoke checklist;
- `test_cases.md` — detailed test cases for critical flows;
- `bug_reports.md` — real defects discovered during development and deployment;
- `../tests/e2e/` — black-box API smoke/security tests against a deployed environment.

## Architecture under test

Telegram user -> Bot / Mini App -> FastAPI -> Services -> Repositories -> SQLAlchemy/SQLite

Additional integrations:

- Telegram signed WebApp `initData` for authentication;
- Telegram bot notifications for admins and users;
- Alembic for schema migrations;
- Railway for production deployment and persistent volume storage.

## Useful endpoints

Public:

- `GET /health`
- `GET /categories/`
- `GET /dishes/{category_id}`

Protected by `X-Telegram-Init-Data`:

- `GET /cart`
- `POST /cart/add`
- `POST /cart/remove`
- `DELETE /cart`
- `GET /profile`
- `PUT /profile`
- `GET /orders/history`
- `GET /orders/history/{order_id}`
- `POST /orders`

## Running E2E smoke tests

Install dev dependencies:

```bash
pip install -r requirements-dev.txt
```

Set the environment URL:

```powershell
$env:HOMELY_BASE_URL="https://homely-production-7bdf.up.railway.app"
```

Run public and negative-auth tests:

```bash
pytest -m "smoke or security" -v
```

For positive Telegram-auth tests additionally set `BOT_TOKEN` and `TEST_TELEGRAM_ID`. Secrets must never be committed to Git.

## Execution evidence

See `test_run_2026-12-07.md` for observed and user-reported manual results. BUG-007 and BUG-008 document the current catalogue incident; previous bug IDs are retained. The automated suite uses public read-only requests and negative authentication checks; positive authentication and write flows are planned, not implemented in this package.
