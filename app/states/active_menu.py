import asyncio

active_menu_messages: dict[int, int] = {}
user_locks: dict[int, asyncio.Lock] = {}


def get_active_menu_message_id(user_id: int) -> int | None:
    return active_menu_messages.get(user_id)


def set_active_menu_message_id(user_id: int, message_id: int) -> None:
    active_menu_messages[user_id] = message_id


def get_user_lock(user_id: int) -> asyncio.Lock:
    if user_id not in user_locks:
        user_locks[user_id] = asyncio.Lock()

    return user_locks[user_id]
