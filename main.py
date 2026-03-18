import asyncio
import logging
from aiogram import Bot, Dispatcher
from config_data import load_config
from handlers import user_handlers, other_handlers
from keyboard.keyboard import set_main_menu

# Инициализируем логгер
logger = logging.getLogger(__name__)


async def main():
    # Конфигурируем логирование
    logging.basicConfig(
        level=logging.INFO,
        format='%(filename)s:%(lineno)d #%(levelname)-8s '
               '[%(asctime)s] - %(name)s - %(message)s')

    # Вывод в консоль о начале запуска бота
    logger.info('Start_bot')

    # Загрузка переменных из пакета config_data
    config = load_config('.env')

    # Создаем объекты бота и диспетчера
    bot = Bot(config.tg_bot.token, parse_mode='HTML')
    dp = Dispatcher()

    # Добавление меню в бота
    await set_main_menu(bot)

    # Регистриуем роутеры в диспетчере
    dp.include_router(user_handlers.router)
    dp.include_router(other_handlers.router2)

    # Пропускаем накопившиеся апдейты и запускаем polling
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

# # Загрузка переменных из пакета config_data
# config = load_config('.env')
# BOT_TOKEN = config.tg_bot.token
# PASSWORD = config.tg_bot.admin_pass

# # Создаем объекты бота и диспетчера
# bot = Bot(BOT_TOKEN, parse_mode='HTML')
# dp = Dispatcher()

# dp.include_router(user_handlers.router)
# dp.include_router(other_handlers.router2)

# news = []  # список уже отправленных новостей пользователю, !!! необходимо перенести в БД

#
# # команда /start
# @dp.message(CommandStart())
# async def start(message: Message):
#     if await filters.is_admin(message.chat.id):
#         await message.answer('Вы авторизованы!')
#     else:
#         await message.answer('Для использования бота введи ключ...')
#
#
# @dp.message(F.text.lower().in_(['kurd', 'irak']), filters.IsAdmin())
# async def start(message: Message):
#     get_json(message.text)
#     dct = await collect_data()
#     if set(list(dct.keys())) - set(news):
#         print(list(dct.keys()))
#         print(news)
#         for k, v in dct.items():
#             if k not in news:
#                 news.append(k)
#                 # await message.answer(f"{k}\n{v['Body']}")
#                 await message.answer_photo(photo=v['Image'],
#                                            caption=f'{v["Body"]}\n{hlink(title="Ссылка на статью", url=k)}')
#     else:
#         await message.answer('Свежих новостей нет!')
#
#
# # обработка остальных(любых) сообщений
# @dp.message()
# async def login(message: Message):
#     if await filters.is_admin(message.chat.id):
#         await message.answer("Вы уже авторизованы!\nИспользуйте доступные команды")
#     else:
#         if message.text == PASSWORD:
#             with open('filters/users.txt', 'a') as file:
#                 file.write(f"{message.chat.id}\n")
#             await message.answer('Вы прошли авторизацию!\nИспользуйте доступные команды')
#         else:
#             await message.answer('Для использования бота введи ключ...')

# if __name__ == '__main__':
# dp.run_polling(bot)
