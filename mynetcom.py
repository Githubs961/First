import datetime
import time
import telebot
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service

# import translate
# import socket
# from translate import Translator

start = datetime.datetime.now()  # текущее время и дата(для подсчета затраченного времени на скрипт)
API_TOKEN = "6353591851:AAF4xyFwMHZdkqwThDbJ_tTsv7y3QEWRUg8"  # Токен телеграм бота
CHANNEL_NAME = "@askerihaberleri"  # Имя канала(ссылка)
CHAT_ID: int = -1001872670494  # id канала

bot = telebot.TeleBot(API_TOKEN)  # для библиотеки telebot

# Списки
keywords = ["MİT", "Genelkurmay", "Kuvvetleri", "terör", "asker", "tugay", "kommando", "MSB", "Milli Güvenlik",
            "Orgeneral", "Korgeneral", "Tümgeneral", "TSK"]
links = []
# Работа браузера в фоновом режиме
options = webdriver.FirefoxOptions()
options.add_argument('--headless')

service = Service(executable_path='C:\\Users\\PCmy\\PycharmProjects\\parseHaberler\\Firefoxdriver\\geckodriver.exe')
browser = webdriver.Firefox(service=service, options=options)
# browser = webdriver.Firefox(
#     executable_path="C:\\Users\\PCmy\\PycharmProjects\\parseHaberler\\Firefoxdriver\\geckodriver.exe",
#     options=options)
# Основа программы
url = "https://www.mynet.com/son-dakika-haberleri", "https://www.mynet.com/guncel-son-dakika-haberleri"
browser.implicitly_wait(25)  # пауза если требуется
# socket.create_connection(('andes-1-47', )
# tr = trans.translate("Привет")8181), timeout=2)
# # trans = translate.Translator(to_lang=''
# print(tr)
while True:
    try:
        for link in url:
            #browser.get(url=link)
            try:
                # время ожидания загрузки страницы (если долго грузится)
                browser.set_page_load_timeout(5)
                browser.get(url=link)
            except:
                pass
                #ActionChains(browser).send_keys(Keys.ESCAPE).click()
            #browser.refresh()
            #time.sleep(1)
            with open('news.html', 'w', encoding='utf-8') as file:
                file.write(browser.page_source)
            haberler = browser.find_elements(By.CLASS_NAME, "card-body")  # Добавление в список всех новостей с сайта
            del haberler[9:]
            for i in range(8):
                for key in keywords:
                    if key.lower() in haberler[i].text.lower():  # Поиск ключа в тексте статьи
                        elem = haberler[i].find_element(By.CSS_SELECTOR, ".card-body [href]").get_attribute('href')
                        time.sleep(1)
                        # browser.switch_to.window(browser.window_handles[1])  # Переход на вкладку с интересной новостью
                        # time.sleep(1)  # пауза 1 сек
                        if elem[-12:] not in str(links):  # проверка не полной ссылки, а только ID
                            links.append(elem)  # Добавление интересной ссылки mynetcom.py в список
                            print("КЛЮЧ:", key, "ID:", elem[-12:])
                            print("ТЕКСТ СТАТЬИ:", haberler[i].text)
                            print(elem)
                            # отправка в тг канал:
                            bot.send_message(CHAT_ID, links[-1])
                        # browser.switch_to.window(browser.window_handles[0])  # Переход на 1 вкладку
                        break
        if len(links) > 60:
            links.clear()
        print("Количество ссылок:", len(links))
        finish = datetime.datetime.now()  # текущее время и дата(для подсчета затраченного времени на скрипт)
        spend_time = finish - start
        print("Время выполнения скрипта", spend_time)
        time.sleep(1200)
    except Exception as ex:
        print(ex)
        browser.quit()
        continue
    # finally:
    #     browser.close()
    #     browser.quit()

# urll= f"https://api.telegram.org/bot{API_TOKEN}/sendMessage?chat_id={CHAT_ID}&text={message}"

# Удобный цикл код:
# linkss = [elem.get_attribute('href') for elem in elems]        https://www.rudaw.net/turkish/news?CategoryID=412967
