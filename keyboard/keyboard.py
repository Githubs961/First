from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from aiogram.types import BotCommand
from aiogram import Bot
from lexicon.lexicon import LEXICON_COMMANDS
# Создаем объекты кнопок
btn_1 = KeyboardButton(text='irak')
btn_2 = KeyboardButton(text='kurd')

# Создаем объект клавиатуры, добавляя кнопки
keyboard = ReplyKeyboardMarkup(keyboard=[[btn_1],[btn_2]],
                               resize_keyboard=True,
                               one_time_keyboard=True)


# Создание меню бота
async def set_main_menu(bot: Bot):
    main_menu = [BotCommand(command=com,
                            description=des)
                 for com, des in LEXICON_COMMANDS.items()]
    await bot.set_my_commands(main_menu)



