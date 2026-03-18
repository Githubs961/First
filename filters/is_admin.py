from aiogram.filters import BaseFilter
from aiogram.types import Message


# Проверка на админку по ID для Фильтров
class IsAdmin(BaseFilter):
    async def __call__(self, message: Message) -> bool:
        with open('filters/users.txt') as usr:
            users = usr.read().split()
        return str(message.from_user.id) in users


# Проверка на админку по ID
async def is_admin(chat_id):
    with open('filters/users.txt') as usr:
        users = usr.read().split()
    return str(chat_id) in users
