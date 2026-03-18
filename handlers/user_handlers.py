from aiogram import Router
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove, URLInputFile
from aiogram.filters import Command, CommandStart
from aiogram import F
from aiogram.utils.markdown import hlink
from filters.is_admin import is_admin, IsAdmin
from rudaw import collect_data, get_json
from lexicon.lexicon import LEXICON_RU
from keyboard.keyboard import keyboard
import urllib.request


# Инициализируем роутер уровня модуля
router = Router()

# Фильтр для роутера, применяется ко всем хэндлерам
router.message.filter(IsAdmin())

news = []  # список уже отправленных новостей пользователю, !!! необходимо перенести в БД


@router.message(CommandStart())
async def process_start_command(message: Message):
    if await is_admin(message.chat.id):
        await message.answer(text=LEXICON_RU['admin'],
                             reply_markup=keyboard)
    else:
        await message.answer(LEXICON_RU['/start'])


@router.message(Command(commands=['help']))
async def process_help_command(message: Message):
    await message.answer(text=LEXICON_RU['/help'])


@router.message(F.text.lower().in_(['kurd', 'irak']))
async def start(message: Message):
    get_json(message.text)
    dct = await collect_data()
    if set(list(dct.keys())) - set(news):
        print(list(dct.keys()))
        for k, v in dct.items():
            if k not in news:
                news.append(k)
                # скачиваю фото, напрямую не получается отправить ссылку
                img = URLInputFile(v['Image'])
                await message.answer_photo(photo= img,
                                           caption=f'{v["Body"]}\n{hlink(title="Ссылка на статью", url=k)}',
                                           reply_markup=keyboard)
                # await message.answer(text=f'{v["Image"]}\n{hlink(title="Ссылка на статью", url=k)}',
                #                      reply_markup=keyboard)

    else:
        await message.answer(text=LEXICON_RU['not_news'],
                             reply_markup=keyboard)
