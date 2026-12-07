from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.routers.cart import router as cart_router
from app.api.routers.categories import router as categories_router
from app.api.routers.dish_images import router as dish_images_router
from app.api.routers.dishes import router as dishes_router
from app.api.routers.orders import router as orders_router
from app.api.routers.profile import router as profile_router

BASE_DIR = Path(__file__).resolve().parents[2]
WEBAPP_DIR = BASE_DIR / "webapp"

app = FastAPI(
    title="Homely API",
    description="API для Telegram Mini App Homely.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def disable_webapp_cache(request: Request, call_next):
    response = await call_next(request)

    if request.url.path == "/app" or request.url.path.startswith("/webapp/"):
        response.headers["Cache-Control"] = "no-store"

    return response


app.include_router(categories_router)
app.include_router(dishes_router)
app.include_router(dish_images_router)
app.include_router(cart_router)
app.include_router(orders_router)
app.include_router(profile_router)

app.mount(
    "/webapp",
    StaticFiles(directory=WEBAPP_DIR),
    name="webapp",
)


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "status": "ok",
        "message": "Homely API работает",
    }


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
    }


@app.get(
    "/app",
    include_in_schema=False,
)
async def webapp() -> FileResponse:
    return FileResponse(
        WEBAPP_DIR / "index.html",
    )