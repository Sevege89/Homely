import httpx
import pytest


@pytest.mark.live
@pytest.mark.smoke
@pytest.mark.parametrize(
    "endpoint",
    [
        "/app",
        "/webapp/app.js",
        "/webapp/styles.css",
    ],
)
def test_webapp_cache_control(base_url: str, endpoint: str) -> None:
    response = httpx.get(
        f"{base_url}{endpoint}",
        timeout=10.0,
    )

    assert response.status_code == 200
    assert "no-store" in response.headers.get("Cache-Control", "")