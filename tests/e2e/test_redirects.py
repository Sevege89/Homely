import httpx
import pytest


@pytest.mark.live
@pytest.mark.smoke
def test_dishes_redirect_preserves_https(base_url: str) -> None:
    with httpx.Client(
        base_url=base_url,
        timeout=10.0,
        follow_redirects=False,
    ) as client:

        categories = client.get("/categories/")

        assert categories.status_code == 200
        assert categories.json()

        category_id = categories.json()[0]["id"]

        response = client.get(f"/dishes/{category_id}/")

        assert response.status_code == 307
        assert response.headers["location"] == (
            f"{base_url}/dishes/{category_id}"
        )

        redirected_response = client.get(
            response.headers["location"]
        )

        assert redirected_response.status_code == 200
        assert isinstance(redirected_response.json(), list)