# Homely regression checklist

Legend: P0 — blocks core business flow/security; P1 — major functionality; P2 — secondary/UI behaviour.

## Deployment / smoke

- [ ] P0 `GET /health` returns `200` and `{"status":"healthy"}`.
- [ ] P0 `/app` opens without 5xx.
- [ ] P0 Telegram bot responds to `/start`.
- [ ] P0 Mini App opens from Telegram and loads catalogue.
- [ ] P0 Railway service stays Online after restart.
- [ ] P0 Persistent DB survives application redeploy/restart.
- [ ] P0 `alembic upgrade head` succeeds on a completely empty database.
- [ ] P1 Re-running `alembic upgrade head` is idempotent and does not recreate existing tables.

## Authentication / authorization

- [ ] P0 Protected endpoint without `X-Telegram-Init-Data` returns `401`.
- [ ] P0 Invalid Telegram signature returns `401`.
- [ ] P0 `initData` older than 24 hours returns `401`.
- [ ] P0 `auth_date` more than 5 minutes in the future returns `401`.
- [ ] P0 User ID is taken from validated Telegram `initData`, not from request body/query params.
- [ ] P0 User cannot request an order belonging to another user.
- [ ] P1 Reopening Mini App creates a fresh valid Telegram session.

## Catalogue

- [ ] P1 `GET /categories/` returns category list.
- [ ] P1 Category has `id`, `name`, `emoji`, `callback_data`.
- [ ] P1 `GET /dishes/{category_id}` returns only dishes of requested category.
- [ ] P1 Dish contains `id`, `name`, `description`, `price`, `photo`, `category_id`.
- [ ] P2 Category with no dishes displays empty state correctly.
- [ ] P1 Admin can create a category from the current admin menu.
- [ ] P1 Duplicate category name is rejected.
- [ ] P1 Admin can edit category name/icon.
- [ ] P1 Admin can delete category according to business rules.

## Cart

- [ ] P0 Add one dish to empty cart.
- [ ] P0 Add same dish twice -> quantity increases to 2, no duplicate logical line.
- [ ] P0 Add two different dishes -> total quantity and total price are correct.
- [ ] P0 Remove quantity from 2 -> quantity becomes 1.
- [ ] P0 Remove item with quantity 1 -> item disappears.
- [ ] P1 Remove dish that is not in cart does not corrupt cart.
- [ ] P0 Clear cart -> empty items, quantity 0, price 0.
- [ ] P0 Cart totals equal sum of `price * quantity` for all items.
- [ ] P1 Cart remains associated with authenticated user only.

## Delivery profile

- [ ] P1 `GET /profile` returns current user's profile.
- [ ] P1 Required values are trimmed before saving.
- [ ] P1 `delivery_name` shorter than 2 chars -> `422`.
- [ ] P1 phone shorter than 6 chars -> `422`.
- [ ] P1 address shorter than 5 chars -> `422`.
- [ ] P1 fields exceeding max length -> `422`.
- [ ] P1 whitespace-only optional address comment is normalized to empty/None.
- [ ] P1 `is_complete=true` only when delivery name, phone and address exist.

## Checkout / orders

- [ ] P0 Checkout with valid non-empty cart returns `201`.
- [ ] P0 Checkout with empty cart returns `400`.
- [ ] P0 New order starts with status `NEW`.
- [ ] P0 Order total equals cart total at checkout moment.
- [ ] P0 Order items store dish name and price snapshot.
- [ ] P0 Cart is cleared after successful order creation.
- [ ] P0 Database rollback occurs when order creation fails before commit.
- [ ] P1 Comment is trimmed before save.
- [ ] P1 Empty/whitespace comment becomes `None`.
- [ ] P1 Comment longer than 500 chars -> `422`.
- [ ] P1 Admin notification is sent after order creation.
- [ ] P0 Telegram notification failure does not roll back an already created order.

## Order history / statuses

- [ ] P1 History returns current user's orders only.
- [ ] P1 History is sorted newest first.
- [ ] P1 Order card contains status, amount, quantity and timestamps.
- [ ] P0 Invalid/non-positive order ID -> `422`.
- [ ] P0 Missing/non-owned order -> `404`.
- [ ] P1 Admin can move order through expected statuses.
- [ ] P1 User receives status-change notification.
- [ ] P1 Mini App reflects status changes after refresh/auto-refresh.
- [ ] P1 Completed/cancelled orders are displayed consistently in history.

## Compatibility / UI

- [ ] P1 Mini App works in Telegram Android.
- [ ] P1 Mini App works in Telegram Desktop/Web where supported.
- [ ] P1 Back navigation does not lose cart unexpectedly.
- [ ] P2 Long dish/category names do not break layout.
- [ ] P2 Empty/loading/error states are understandable to user.
