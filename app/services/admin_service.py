from config import ADMIN_IDS


class AdminService:
    @staticmethod
    def is_admin(user_id: int) -> bool:
        return user_id in ADMIN_IDS
