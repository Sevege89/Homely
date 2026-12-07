import httpx
import pytest


@pytest.mark.live
@pytest.mark.smoke
def test_health_endpoint(base_url: str) -> None:
    response = httpx.get(f"{base_url}/health", timeout=10.0)

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


@pytest.mark.live
@pytest.mark.smoke
def test_root_endpoint(base_url: str) -> None:
    response = httpx.get(f"{base_url}/", timeout=10.0)

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"


@pytest.mark.live
@pytest.mark.smoke
def test_categories_contract(base_url: str) -> None:
    response = httpx.get(f"{base_url}/categories/", timeout=10.0)

    assert response.status_code == 200
    categories = response.json()
    assert isinstance(categories, list)

    for category in categories:
        assert {"id", "name", "emoji", "callback_data"} <= category.keys()


@pytest.mark.live
@pytest.mark.smoke
def test_mini_app_is_available(base_url: str) -> None:
    response = httpx.get(f"{base_url}/app", timeout=10.0, follow_redirects=True)

    assert response.status_code == 200
    assert "text/html" in response.headers.get("content-type", "")


@pytest.mark.live
@pytest.mark.smoke
def test_dishes_by_category(base_url: str) -> None:
    # Use current catalogue data instead of hard-coded category IDs.
    with httpx.Client(base_url=base_url, timeout=10.0, follow_redirects=False) as client:
        categories_response = client.get("/categories/")
        assert categories_response.status_code == 200
        categories = categories_response.json()
        assert isinstance(categories, list)
        assert categories, "Smoke environment must contain categories"

        for category in categories:
            category_id = category["id"]
            response = client.get(f"/dishes/{category_id}")
            assert response.status_code == 200, f"Category {category_id}: {response.status_code}"
            dishes = response.json()
            assert isinstance(dishes, list)
            for dish in dishes:
                assert {"id", "name", "description", "price", "photo", "category_id"} <= dish.keys()
                assert dish["category_id"] == category_id
                assert isinstance(dish["price"], int)
                assert dish["price"] >= 0
