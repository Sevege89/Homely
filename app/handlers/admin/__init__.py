from aiogram import Router

from app.handlers.admin.dishes import router as dishes_router
from app.handlers.admin.panel import router as panel_router

router = Router()

router.include_router(panel_router)
router.include_router(dishes_router)
