import datetime
import time

import fake_useragent.fake
# from fake_useragent import UserAgent
import requests
import telebot
from bs4 import BeautifulSoup

#ua = UserAgent()
start = datetime.datetime.now()  # текущее время и дата(для подсчета затраченного времени на скрипт)
API_TOKEN = "6353591851:AAF4xyFwMHZdkqwThDbJ_tTsv7y3QEWRUg8"  # Токен телеграм бота
CHANNEL_NAME = "@askerihaberleri"  # Имя канала(ссылка)
CHAT_ID: int = -1001872670494  # id канала

bot = telebot.TeleBot(API_TOKEN)  # для библиотеки telebot

# Списки
keywords = ["MİT", "Genelkurmay", "Kuvvetler", "terör", "asker", "tugay", "kommando", "MSB", "Milli Güvenlik",
            "Orgeneral", "Korgeneral", "Tümgeneral", "TSK", "alay", 'hudut']

url = "https://www.mynet.com/son-dakika-haberleri", "https://www.mynet.com/guncel-son-dakika-haberleri"

links = []


# Функция загрузки страницы и вызова функции для поиска интересных новостей
def download_page(url_list):
    for link in url_list:
        response = requests.get(url=link)  # , headers={'user-agent': f'{ua.firefox}'}
        with open('news.html', 'w', encoding='utf-8') as file_write:
            file_write.write(response.text)
        find_and_send_news()


# Поиск интересной новости и отправка в тг канал
def find_and_send_news():
    with open('news.html', 'r', encoding='utf-8') as file_read:
        src = file_read.read()
    soup = BeautifulSoup(src, "lxml")
    for i in soup.find_all(class_='card-body')[:10]:
        for key in keywords:
            # Проверка по ключевым словам и на уникальность ссылки по id-статьи
            if key.lower() in i.text.strip().lower() and i.find('a').get('href').split('-')[-1] not in ''.join(links):
                links.append(i.find('a').get('href'))
                bot.send_message(CHAT_ID, links[-1])
                print("Ключ:", key, "Ссылка:", i.find('a').get('href'))
                print("Текст статьи:", i.text.strip())
                break


# Основа программы
while True:
    try:
        download_page(url)
        if len(links) > 30:
            links.clear()
        print("Количество ссылок:", len(links))
        finish = datetime.datetime.now()  # текущее время и дата(для подсчета затраченного времени на скрипт)
        spend_time = finish - start
        print("Время выполнения скрипта", spend_time)
        time.sleep(1200)
    except Exception as ex:
        print(ex)
        continue




