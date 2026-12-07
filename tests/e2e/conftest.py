import os

import pytest


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv(
        "HOMELY_BASE_URL",
        "https://homely-production-7bdf.up.railway.app",
    ).rstrip("/")
