import json
import requests
import fake_useragent.fake

ua = fake_useragent.fake.UserAgent

headers = {
'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,'
               'application/signed-exchange;v=b3;q=0.7',
'useragent': f'{ua.random}'
}

urls = {'kurd': 'https://www.rudaw.net/API/News/Listing/412967?Tag=&CurrentPage=1&lang=Turkish',  # ссылка на json Курд
        'irak': 'https://www.rudaw.net/API/News/Listing/412973?Tag=&CurrentPage=1&lang=Turkish'}  # Ирак

s = requests.Session()


# Сохраняем json файл по указанной ссылке
def get_json(category_news):
    s.cookies.clear()
    response = s.get(urls[category_news], headers=headers)
    with open('cache/rudaw.json', 'w', encoding='utf-8') as file:
        json.dump(response.json(), file, indent=4, ensure_ascii=False)


# Парсинг json файла
async def collect_data():
    interesting_news = {}
    keys = ['MSB', 'PKK', 'asker', 'genelkurmay', ' IŞİD', 'Peşmerge', 'Komutan']
    while True:
        with open('cache/rudaw.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
            for item in data['Data']['CategoryNews']['Articles']:
                for key in keys:
                    if key.lower() in item.get('BodyStripped').lower() and item.get(
                            'Link') not in interesting_news.keys():
                        # interesting_news.append(item.get('Images'))
                        interesting_news[item.get('Link')] = {'Image': item.get('Image'),
                                                              'Body': item.get('Title'),
                                                              }
        # interesting_news = reversed(interesting_news.items())
        return interesting_news


def main():
    pass


if __name__ == "__main__":
    main()
