# Critical test cases

## TC-001 — Protected endpoint without Telegram initData

**Priority:** P0  
**Type:** Security / API

**Preconditions:** deployed API is available.

**Steps:**
1. Send `GET /profile` without `X-Telegram-Init-Data`.

**Expected result:**
- HTTP `401`;
- response explains that Telegram authorization data was not provided;
- no user profile data is returned.

---

## TC-002 — Invalid Telegram initData signature

**Priority:** P0  
**Type:** Security / API

**Steps:**
1. Send `GET /profile` with a fabricated `X-Telegram-Init-Data` header and invalid hash.

**Expected result:** HTTP `401`; request is not authenticated.

---

## TC-003 — Expired Telegram session

**Priority:** P0  
**Type:** Security / boundary

**Steps:**
1. Generate correctly signed initData with `auth_date` older than 24 hours.
2. Send `GET /profile`.

**Expected result:** HTTP `401`; response says the Telegram session is stale.

---

## TC-004 — Add same dish twice

**Priority:** P0  
**Type:** Functional / API

**Preconditions:** authenticated user exists; cart is empty; valid dish exists.

**Steps:**
1. `POST /cart/add` with dish ID.
2. Repeat the same request.
3. `GET /cart`.

**Expected result:**
- one logical cart item for the dish;
- quantity = 2;
- `total_quantity` = 2;
- total price = `dish.price * 2`.

---

## TC-005 — Remove last unit from cart

**Priority:** P0

**Preconditions:** cart contains one unit of a dish.

**Steps:** `POST /cart/remove` for that dish.

**Expected result:** item is removed; cart totals become zero when no other items remain.

---

## TC-006 — Checkout empty cart

**Priority:** P0  
**Type:** Negative / business rule

**Preconditions:** authenticated user has empty cart.

**Steps:** `POST /orders` with valid authorization.

**Expected result:** HTTP `400`, detail indicates empty cart; no order is created.

---

## TC-007 — Successful checkout

**Priority:** P0  
**Type:** Integration

**Preconditions:** authenticated user has valid items in cart.

**Steps:**
1. Record cart items and total.
2. `POST /orders`.
3. `GET /cart`.
4. `GET /orders/history`.

**Expected result:**
- HTTP `201`;
- new order status = `NEW`;
- order total equals previous cart total;
- order contains snapshots of dish name, quantity and price;
- cart is empty;
- order appears in history.

---

## TC-008 — User cannot read another user's order

**Priority:** P0  
**Type:** Authorization / IDOR

**Preconditions:** user A and user B exist; order belongs to A.

**Steps:** authenticate as B and request `GET /orders/history/{A_order_id}`.

**Expected result:** HTTP `404`; order details are not disclosed.

---

## TC-009 — Profile trims whitespace

**Priority:** P1

**Steps:** send `PUT /profile` with leading/trailing spaces in required text fields.

**Expected result:** persisted/returned values are trimmed; `is_complete=true` for valid profile.

---

## TC-010 — Profile boundary validation

**Priority:** P1  
**Type:** Boundary / validation

**Steps:** send profile with delivery name length 1.

**Expected result:** HTTP `422`; invalid data is not saved.

---

## TC-011 — Order comment max length

**Priority:** P1

**Steps:** send `POST /orders` with a comment of 501 characters.

**Expected result:** HTTP `422`; order is not created.

---

## TC-012 — Notification failure after successful order

**Priority:** P0  
**Type:** Resilience / integration

**Preconditions:** simulate Telegram admin notification failure after DB commit.

**Steps:** complete checkout.

**Expected result:** order remains successfully created and API does not turn the business operation into a failure solely because notification sending failed.

---

## TC-013 — Clean database migration

**Priority:** P0  
**Type:** Deployment / DB

**Preconditions:** completely empty SQLite database.

**Steps:** run `python -m alembic upgrade head`.

**Expected result:** all required tables are created; migration reaches `head`; no `table already exists` or `no such table` errors.

---

## TC-014 — Repeated migration startup

**Priority:** P0

**Preconditions:** database is already at Alembic head.

**Steps:** run `python -m alembic upgrade head` again.

**Expected result:** command succeeds without destructive/repeated DDL.
