# Real bug reports discovered in Homely

These defects are based on issues actually encountered during implementation/deployment.

## BUG-001 — Railway production cannot start because runtime dependencies are missing

**Severity:** Critical  
**Priority:** P0  
**Area:** Deployment / dependencies

**Steps to reproduce:**
1. Deploy the application to Railway using the repository requirements.
2. Start `main.py`.

**Actual result:** application crashes with `ModuleNotFoundError: No module named 'uvicorn'`.

**Expected result:** all runtime dependencies required by `main.py` are installed and service starts.

**Root cause:** FastAPI/Uvicorn were used by application code but missing from deployment requirements.

**Fix:** add explicit runtime dependencies to requirements.

---

## BUG-002 — Clean production DB cannot be initialized by existing Alembic chain

**Severity:** Critical  
**Priority:** P0  
**Area:** Database migrations

**Steps to reproduce:**
1. Point `DATABASE_URL` to a new empty SQLite file.
2. Run `alembic upgrade head`.

**Actual result:** migration chain assumes legacy core tables already exist; partial DDL creates `users`, later migration fails, and subsequent runs fail with `table users already exists`.

**Expected result:** migrations from base to head must initialize a completely empty environment consistently.

**Fix:** add a base migration for core catalogue/cart tables and link the existing migration history to it.

---

## BUG-003 — Railway start command references non-existent `create_database` function

**Severity:** Critical  
**Priority:** P0  
**Area:** Deployment configuration

**Steps to reproduce:** configure Railway start command to import `create_database` from `app.database.init_db`.

**Actual result:** container crash loop with `ImportError: cannot import name 'create_database'`.

**Expected result:** deployment command invokes only functions/commands that actually exist in the repository.

**Fix:** use Alembic as the single source of DB schema initialization: `python -m alembic upgrade head && python main.py`.

---

## BUG-004 — Admin "Create category" action routes user to obsolete flow instead of creating category

**Severity:** Major  
**Priority:** P1  
**Area:** Telegram admin panel

**Steps to reproduce:**
1. Open admin panel.
2. Open menu management.
3. Press create category.

**Actual result:** bot displays message that category creation works through the old section.

**Expected result:** category should be created through the current admin menu flow.

**Fix:** implement category creation state flow (name, icon, custom/no icon, duplicate validation) in the current admin menu.

---

## BUG-005 — Telegram Mini App identity must not be trusted from client-provided user ID

**Severity:** Critical  
**Priority:** P0  
**Area:** Security / authorization

**Risk:** a client-controlled Telegram ID would allow requesting another user's cart/profile/orders (IDOR-style access).

**Expected behaviour:** backend derives Telegram user identity only after validating signed Telegram WebApp `initData`.

**Fix implemented:** protected API endpoints use `X-Telegram-Init-Data`; backend validates signature, checks user presence, 24-hour maximum session age and allowed clock skew, then uses the verified Telegram ID.

---

## BUG-006 — Mini App order data can look stale after checkout/status change

**Severity:** Major  
**Priority:** P1  
**Area:** Mini App / order history

**Actual risk:** user can see stale cart/order status after successful business operation until manual navigation/reload.

**Expected result:** cart/history/status reflects backend state after checkout and subsequent status changes.

**Fix implemented:** refresh order history after checkout and periodically refresh order statuses.


---

## BUG-007 — Dishes fail to load in Telegram Mini App

**Session alias:** BUG-001 (2026-12-07 triage; existing portfolio IDs retained)

**Severity:** Critical for the Mini App ordering flow
**Priority:** High
**Environment:** Railway production, Telegram Desktop / Android
**Affected revision:** `372de4f`

**Steps:** open Mini App, select a populated category.

**Actual:** error message instead of dishes. The regular Telegram bot displays dishes.

**Expected:** dishes of the selected category are displayed.

**Evidence:** `GET /dishes/1` returned 200 with JSON; `GET /dishes/1/` returned 307 with an `http://` Location. Frontend requested the latter form.

**Fix:** commit `ba13843` removed the trailing slash from the frontend URL. Desktop retest passed; Android still sent `GET /dishes/2/` (307 in Railway logs). Android retest passed after using the Mini App reload action. This supports stale frontend caching; browser-level mixed-content blocking was inferred rather than directly observed.

**Status:** Closed for the reported scenario, based on manual retest. No backend change to support both URL forms was applied.

---

## BUG-008 — HTTPS request redirects to HTTP on non-canonical dishes route

**Session alias:** BUG-004 (2026-12-07 triage)
**Environment:** Railway production
**Steps:** `curl.exe -i https://homely-production-7bdf.up.railway.app/dishes/1/`
**Actual:** 307 with Location `http://homely-production-7bdf.up.railway.app/dishes/1`.
**Expected:** any redirect from an HTTPS endpoint preserves HTTPS (or the route is handled directly).
**Fix:** Railway environment proxy trust configured via `FORWARDED_ALLOW_IPS`.

**Retest (2026-12-07):** `GET /dishes/1/` returned 307 with HTTPS Location; canonical URL returned 200; following the redirect returned 200 with three dishes. Regression test `tests/e2e/test_redirects.py::test_dishes_redirect_preserves_https` passed locally, as did the full 12-test suite.

**Status:** Closed for the verified Railway scenario; CI regression run pending. Proxy trust must be reviewed if the network topology changes.
