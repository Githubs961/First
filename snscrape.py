import asyncio
import email
import imaplib
from aiogram import Bot, Dispatcher
from config_data import load_config
import time
import logging


config = load_config('.env')

bot = Bot(token=config.tg_bot.token)
dp = Dispatcher()
#dp.start_polling(bot)


async def send_msg(_id, mess):
    await bot.send_message(_id, text=mess)


# Инициализируем логгер
logger = logging.getLogger(__name__)


# IMAP
async def main():
    while True:
        # Конфигурируем логирование
        logging.basicConfig(
            level=logging.INFO,
            format='%(filename)s:%(lineno)d #%(levelname)-8s '
                   '[%(asctime)s] - %(name)s - %(message)s')

        # Вывод в консоль о начале запуска бота
        logger.info('Start_bot')

        mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)
        mail.login('playmarket9618113@gmail.com', 'jfveqkaiazkigihv')  # пароль из настроек безопасности почты
        mail.select('INBOX')
        result, data = mail.search(None, 'All')  # ,'news@kwork.ru'

        list_mail = data[0].split()
        for i in list_mail[-3:-4:-1]:
            status, msg_data = mail.fetch(i, "(RFC822)")
            row_mail = msg_data[0][1]
            msg = email.message_from_bytes(row_mail)
            FROM = msg.get("From").split(' ')[1]
            if FROM == '<news@kwork.ru>':
                print(f'НОМЕР СООБЩЕНИЯ: {i}')
                print(f'ОТ КОГО: {msg.get("From")}')
                print(f'КОМУ: {msg.get("To")}')
                print(f'ДАТА: {msg.get("Date")}')
                print(f'ОБЬЕКТ: {msg.get("Subject")}')
                print('CONTENT:')
                message = msg.get("From")
                # for item in msg.walk():
                #     types = item.get_content_type();
                #     if types == 'text/plain' or 'multipart/alternative':
                #         print(item.as_string())
                # print(item.get('Feedback-ID'))
                TO = msg.get("To")
                # Пропускаем накопившиеся апдейты и запускаем polling
                # await bot.delete_webhook(drop_pending_updates=True)
                # await dp.start_polling(bot)
                #await send_msg(_id=758504107, mess=f"Новое сообщение на почте:{TO}\n От {FROM}")
                await send_msg(_id=758504107, mess=f"Новое сообщение на почте:")
        mail.close()
        mail.logout()
        time.sleep(10)


if __name__ == '__main__':
    asyncio.run(main())

# IMBOX

# with Imbox('imap.gmail.com',username='playmarket9618113@gmail.com',
#            password='Play961market',
#            ssl=True,
#            ssl_context=True,
#            starttls=False) as imbox:
#     all_message = imbox.messages()
#     for uid, msg in all_message:
#         print(uid)
