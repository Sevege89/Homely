from aiogram import Router

from app.handlers.admin.categories import router as categories_router
from app.handlers.admin.dishes import router as dishes_router
from app.handlers.admin.menu import router as menu_router
from app.handlers.admin.order_card import router as order_card_router
from app.handlers.admin.order_menu import router as order_menu_router
from app.handlers.admin.order_status import router as order_status_router
from app.handlers.admin.panel import router as panel_router

router = Router()

router.include_router(panel_router)
router.include_router(menu_router)
router.include_router(dishes_router)
router.include_router(categories_router)
router.include_router(order_menu_router)
router.include_router(order_card_router)
router.include_router(order_status_router)