import httpx
import pytest


PROTECTED_GET_ENDPOINTS = (
    "/profile",
    "/cart",
    "/orders/history",
)


@pytest.mark.live
@pytest.mark.security
@pytest.mark.parametrize("endpoint", PROTECTED_GET_ENDPOINTS)
def test_protected_endpoint_rejects_missing_init_data(
    base_url: str,
    endpoint: str,
) -> None:
    response = httpx.get(f"{base_url}{endpoint}", timeout=10.0)

    assert response.status_code == 401


@pytest.mark.live
@pytest.mark.security
@pytest.mark.parametrize("endpoint", PROTECTED_GET_ENDPOINTS)
def test_protected_endpoint_rejects_invalid_init_data(
    base_url: str,
    endpoint: str,
) -> None:
    response = httpx.get(
        f"{base_url}{endpoint}",
        headers={"X-Telegram-Init-Data": "auth_date=1&hash=invalid"},
        timeout=10.0,
    )

    assert response.status_code == 401
