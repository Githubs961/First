import requests
from bs4 import BeautifulSoup

# ls = []
# s = requests.Session()
# respons = s.get(url='https://armeniatoday.am/hy/armenia/facts-about-the-current-situation-at-the-border/')
# # with open('a1plus.am.html', 'w', encoding='utf-8') as file:
# #     file.write(respons.text)
#
# soup = BeautifulSoup(respons.text, 'html.parser')
# news = soup.find_all('a',class_='news-block list')
# for i in news:
#     ls.append(i.text)
#     print(f'https://a1plus.am'+i['href'])
# print(ls)
# print('Всего ссылок: ',len(ls))
ls = []
s = requests.Session()
respons = s.get(url='https://armeniatoday.am/hy/armenia/facts-about-the-current-situation-at-the-border/')
# with open('a1plus.am.html', 'w', encoding='utf-8') as file:
#     file.write(respons.text)

soup = BeautifulSoup(respons.text, 'html.parser')
news = soup.find_all(class_='jeg_postblock_content')
for i in news:
    print(i.find('a')['href'],i.find('a').text)
