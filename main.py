import pandas as pd
import re


def RaitingNaming(raiting):
    if raiting <= 2.0:
        return 'низкий рейтинг'
    elif raiting < 4.5:
        return 'средний рейтинг'
    else:
        return 'высокий рейтинг'

def Task1():
    dataraiting = pd.read_csv('ratings.csv')
    datamovie = pd.read_csv('movies.csv')
    datagroup = dataraiting.groupby('movieId')['rating'].mean()
    datamovienew = datamovie.merge(datagroup, on='movieId', how='left')
    datamovienew['class'] = datamovienew['rating'].apply(RaitingNaming)
    print(datamovienew.info())

def Task2():
    datasearchquery = pd.read_csv('keywords.csv')
    geo_data = {
    'Центр': ['москва', 'тула', 'ярославль'],
    'Северо-Запад': ['петербург', 'псков', 'мурманск'],
    'Дальний Восток': ['владивосток', 'сахалин', 'хабаровск']}

    #Создание словаря городов с регионами в одну строку
    city_region = {}
    for region, cities in geo_data.items():
        for city in cities:
            city_region[city.lower()] = region

    pattern = re.compile('|'.join(map(re.escape, city_region)))
    #Функция поиска совпадений в словаре городов с регионами
    def get_region(keyword):
        match = pattern.search(str(keyword))
        if match:
            return city_region[match.group(0).lower()]
        return 'undefined'

    datasearchquery['region'] = datasearchquery['keyword'].apply(get_region)
    print(datasearchquery.head(10))



while True:
    UserInput = int(input("Введите номер задания: \n"))
    match UserInput:
        case 1:
            Task1()
        case 2:
            Task2()

