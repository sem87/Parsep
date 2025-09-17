from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import datetime
from datetime import datetime
from bs4 import BeautifulSoup
from bs4.element import Tag
from googleteable2tab import *
from dotenv import find_dotenv, load_dotenv
import re

load_dotenv(find_dotenv())

# настройки поиска
# text = "игрушки"
a = 5
wb_t = 7
url = "https://www.ozon.ru"
url_wb = "https://www.wildberries.ru/"
texti = []
# Словарь соответствия месяцев
month_dict = {
    "января": 1, "февраля": 2, "марта": 3, "апреля": 4, "мая": 5, "июня": 6,
    "июля": 7, "августа": 8, "сентября": 9, "октября": 10, "ноября": 11, "декабря": 12
}

options = Options()
options.add_argument(
    "user-agent=Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:84.0) Gecko/20100101 Google Chrome 119.0.6045.160")
options.add_experimental_option('excludeSwitches', ['enable-automation'])  # отключает тестовое ПО
options.add_experimental_option('useAutomationExtension', False)  # прочитать
options.add_argument("--disable-blink-features=AutomationControlled")  # прочитать
# максимальное окно сразу
options.add_argument("start-maximized")
# # Запускает браузер в безголовом режиме (без графического интерфейса, фоном),
# что полезно для автоматизации и тестирования
# options.add_argument('--headless')

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument",
                       {'source': 'delete window.cdc_adoQpoasnfa76pfcZLmcfl_Array'})
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument",
                       {'source': 'delete window.cdc_adoQpoasnfa76pfcZLmcfl_JSON'})
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument",
                       {'source': 'delete window.cdc_adoQpoasnfa76pfcZLmcfl_Object'})
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument",
                       {'source': 'delete window.cdc_adoQpoasnfa76pfcZLmcfl_Promise'})
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument",
                       {'source': 'delete window.cdc_adoQpoasnfa76pfcZLmcfl_Proxy'})
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument",
                       {'source': 'delete window.cdc_adoQpoasnfa76pfcZLmcfl_Symbol'})

"""__________ФОРМИРУЕТ ЗАДАНИЕ_______________"""


def formiruet_zadanie(kol_strok):
    """СЧИТЫВАЕТ ДАННЫЕ ДЛЯ ПАРСИНГА И ФОРМИРУЕТ СПИСОК"""
    for num in range(2, kol_strok, 1):
        yacheika = "A" + str(num)
        stroka = Read2(Nazvanie_operazii='ЧИТАЕМ ', range=f"Задание для парсера!{yacheika}")
        if stroka is not None:  # Исключает None строки
            texti.append(stroka[0])
    print(texti)


"""__________ОЗОН_________"""


def pusk(text):
    """ЗАХОДИТ НА ОЗОН"""
    driver.get(url)
    time.sleep(a)
    time.sleep(a)
    Izmenenie2(Nazvanie_operazii="ВНОСИТ НАИМЕНОВАНИЕ ПОИСКА   ", diapozon_dannich='АНАЛИЗ ОЗОН!A1', znachenie=[[text]])
    time.sleep(a)
    # ПРОТИВ КАПЧИ
    try:
        driver.find_element(By.XPATH, '//button[text()="Обновить"]').click()
    except:
        print('ПРОВЕРКИ НЕ БЫЛО')
    time.sleep(a)
    driver.find_element(By.CSS_SELECTOR, '[placeholder="Искать на Ozon"]').send_keys(text)
    driver.find_element(By.CSS_SELECTOR, '[aria-label="Поиск"]').click()
    time.sleep(a)
    vniz_perehod()
    time.sleep(a)
    # НАЧИНАЕТ ПАРСИТЬ ЭЛЕМЕНТЫ
    parsing()
    # следующая страница ЧЕРЕЗ РОДИТЕЛЬСИЙ ТЕГ
    driver.find_element(By.XPATH, '//div[text()="Дальше"]').find_element(By.XPATH, "..").find_element(By.XPATH,
                                                                                                      "..").click()
    # driver.find_element(By.CLASS_NAME, "eq3").find_elements(By.TAG_NAME, "a")[12].click()
    time.sleep(a)


def next_page():
    vniz_perehod()
    time.sleep(a)
    parsing()
    # следующая страница ЧЕРЕЗ РОДИТЕЛЬСИЙ ТЕГ
    driver.find_element(By.XPATH, '//div[text()="Дальше"]').find_element(By.XPATH, "..").find_element(By.XPATH,
                                                                                                      "..").click()
    # driver.find_element(By.CLASS_NAME, "qe1").find_elements(By.TAG_NAME, "a")[12].click()
    time.sleep(a)


def vniz_perehod():
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(a)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(a)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(a)
    driver.execute_script("window.scrollBy(0, -500);")
    time.sleep(a)


def parsing():
    """ФУНКЦИЯ ПАРСИНГА"""
    # Получение исходного кода страницы Инициализация Beautiful Soup
    soup = BeautifulSoup(driver.page_source, 'lxml')
    # Находим нужный нам html объект по тегу и его id - там хранятся данные о товарах
    items_body = soup.find('div',
                           id='paginatorContent').div.div
    for kartochka in items_body:
        """ЧТО БЫ НЕ БЫЛО ПУСТОТ """
        list_2 = []
        if isinstance(kartochka, Tag) and kartochka.text:
            list_1 = []
            try:
                pars_4(kartochka=kartochka, list_1=list_1)
            except:
                try:
                    pars_1(kartochka=kartochka, list_1=list_1)
                except:
                    avaria(list_1=list_1)
            finally:
                list_2.append(list_1)
                Dobavlenie2(Nazvanie_operazii='ДОБАВЛЯЕМ В ТАБЛИЦУ', diapozon_dannich='АНАЛИЗ ОЗОН!A2',
                            znachenie=list_2)


def pars_4(kartochka, list_1):
    """ОПИСАНИЕ ТОВАРА"""
    opisanie = kartochka.div.find_all("div", recursive=False)[0].a.div.span.text
    list_1.append(opisanie)
    """ЦЕНА ТОВАРА"""
    zena = kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[
        0].div.span.text
    # делает из текста список с числами
    sp_1 = []
    for i_1 in zena:
        if i_1.isdigit():
            sp_1.append(int(i_1))
    # объединение строк
    zena = int(''.join(map(str, sp_1)))
    # добавляет в список
    list_1.append(zena)
    """ЦЕНА ДО СКИДКИ"""
    zena_do_skidki = \
        kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[0].div.find_all(
            "span", recursive=False)[1].text
    # делает из текста список с числами
    sp_2 = []
    for i_2 in zena_do_skidki:
        if i_2.isdigit():
            sp_2.append(int(i_2))
    # объединение строк
    zena_do_skidki = int(''.join(map(str, sp_2)))
    # добавляет в список
    list_1.append(zena_do_skidki)
    """ОТЗОВЫ"""
    try:
        otzivi = \
            kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[3].find_all(
                "span", recursive=False)[1].span.text
        # делает из текста список с числами
        sp_3 = []
        for i_3 in otzivi:
            if i_3.isdigit():
                sp_3.append(int(i_3))
        # объединение строк
        otzivi = int(''.join(map(str, sp_3)))
        # добавляет в список
        list_1.append(otzivi)
    except:
        try:
            otzivi = \
                kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[2].find_all("span",
                                                                                                               recursive=False)[
                    1].span.text
            # делает из текста список с числами
            sp_3 = []
            for i_3 in otzivi:
                if i_3.isdigit():
                    sp_3.append(int(i_3))
            # объединение строк
            otzivi = int(''.join(map(str, sp_3)))
            # добавляет в список
            list_1.append(otzivi)
        except:
            otzivi = "НЕТ ОТЗЫВОВ"
            list_1.append(otzivi)
    """РЕЙТИНГ"""
    try:
        reiting = \
            kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[3].find_all("span",
                                                                                                           recursive=False)[
                0].span.text
        # делает из текста список с числами
        sp_4 = []
        for i_4 in reiting:
            if i_4.isdigit():
                sp_4.append(int(i_4))
        # объединение строк
        reiting = int(''.join(map(str, sp_4)))
        # добавляет в список
        list_1.append(reiting)
    except:
        try:
            reiting = \
                kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[2].find_all("span",
                                                                                                               recursive=False)[
                    0].span.text
            # делает из текста список с числами
            sp_4 = []
            for i_4 in reiting:
                if i_4.isdigit():
                    sp_4.append(int(i_4))
            # объединение строк
            reiting = int(''.join(map(str, sp_4)))
            # добавляет в список
            list_1.append(reiting)
        except:
            reiting = "НЕТ РЕЙТИНГА"
            list_1.append(reiting)
    """ОСТАЛОСЬ ТОВАРА ШТ"""
    try:
        ostatok = kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[
            1].span.text
        list_1.append(ostatok)
    except:
        ostatok = "ОСТАТОК НЕИЗВЕСТЕН"
        list_1.append(ostatok)
    """ЯРЛЫКИ  (распродажа,цена что надо,рассрочка)"""
    try:
        yarlik_1 = kartochka.div.a.div.section.find_all("div", recursive=False)[0].div.div.text
        list_1.append(yarlik_1)
    except:
        yarlik_1 = "..."
        list_1.append(yarlik_1)
    try:
        yarlik_2 = kartochka.div.a.div.section.find_all("div", recursive=False)[1].div.div.text
        list_1.append(yarlik_2)
    except:
        yarlik_2 = "..."
        list_1.append(yarlik_2)
    """ПРЕМИУМ АКАУНТ"""
    try:
        premium_akaunt = kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[
            -1].div.div.span.svg.path
        print(premium_akaunt)
        premium = "ПРЕМИУМ"
        list_1.append(premium)
    except:
        premium_akaunt = "..."
        list_1.append(premium_akaunt)
    """ДАТА ПОЛУЧЕНИЯ"""
    try:
        data_poluchenia = \
            kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[
                4].div.div.button.find_all(
                "div", recursive=False)[0].div.text
        try:
            # Разделение текстовой строки на число и название месяца
            day, month_name = data_poluchenia.split()
            # Получение числового значения месяца из словаря
            month_number = month_dict.get(month_name)
            # Создание объекта даты
            date_obj = datetime(datetime.now().year, month_number, int(day))
            data_razniza = date_obj - datetime.now()
            list_1.append(data_razniza.days)
        except:
            list_1.append(data_poluchenia)
    except:
        try:
            data_poluchenia = kartochka.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[
                3].div.div.button.find_all("div", recursive=False)[0].div.text
            try:
                # Разделение текстовой строки на число и название месяца
                day, month_name = data_poluchenia.split()
                # Получение числового значения месяца из словаря
                month_number = month_dict.get(month_name)
                # Создание объекта даты
                date_obj = datetime(datetime.now().year, month_number, int(day))
                data_razniza = date_obj - datetime.now()
                list_1.append(data_razniza.days)
            except:
                list_1.append(data_poluchenia)
        except:
            list_1.append("НЕ ПОНЯТНО")
    """ССЫЛКА НА КАРТОЧКУ"""
    ssilka = kartochka.div.a.get('href')
    ssilka = "https://www.ozon.ru" + ssilka
    list_1.append(ssilka)


def pars_1(kartochka, list_1):
    """ПРАСИТ С 1 КАРТОЧКОЙ НА ЛИСТЕ """
    """ОПИСАНИЕ ТОВАРА"""
    opisanie = kartochka.find_all("div", recursive=False)[1].div.a.div.span.text
    list_1.append(opisanie)
    """ЦЕНА ТОВАРА"""
    zena = kartochka.find_all("div", recursive=False)[2].find_all("div", recursive=False)[0].div.find_all("span")[
        0].text
    # делает из текста список с числами
    sp_1 = []
    for i_1 in zena:
        if i_1.isdigit():
            sp_1.append(int(i_1))
    # объединение строк
    zena = int(''.join(map(str, sp_1)))
    # добавляет в список
    list_1.append(zena)
    """ЦЕНА ДО СКИДКИ"""
    zena_do_skidki = \
        kartochka.find_all("div", recursive=False)[2].find_all("div", recursive=False)[0].div.find_all("span")[1].text
    # делает из текста список с числами
    sp_2 = []
    for i_2 in zena_do_skidki:
        if i_2.isdigit():
            sp_2.append(int(i_2))
    # объединение строк
    zena_do_skidki = int(''.join(map(str, sp_2)))
    # добавляет в список
    list_1.append(zena_do_skidki)
    """ОТЗОВЫ"""
    try:
        otzivi = kartochka.find_all("div", recursive=False)[1].div.find_all("div", recursive=False)[1].find_all("span",
                                                                                                                recursive=False)[
            1].span.text
        # делает из текста список с числами
        sp_3 = []
        for i_3 in otzivi:
            if i_3.isdigit():
                sp_3.append(int(i_3))
        # объединение строк
        otzivi = int(''.join(map(str, sp_3)))
        # добавляет в список
        list_1.append(otzivi)
    except:
        try:
            otzivi = \
                kartochka.find_all("div", recursive=False)[1].div.find_all("div", recursive=False)[2].find_all("span",
                                                                                                               recursive=False)[
                    1].span.text
            # делает из текста список с числами
            sp_3 = []
            for i_3 in otzivi:
                if i_3.isdigit():
                    sp_3.append(int(i_3))
            # объединение строк
            otzivi = int(''.join(map(str, sp_3)))
            # добавляет в список
            list_1.append(otzivi)
        except:
            otzivi = "НЕТ ОТЗЫВОВ"
            list_1.append(otzivi)
    """РЕЙТИНГ"""
    try:
        reiting = kartochka.find_all("div", recursive=False)[1].div.find_all("div", recursive=False)[1].find_all("span",
                                                                                                                 recursive=False)[
            0].span.text
        # делает из текста список с числами
        sp_4 = []
        for i_4 in reiting:
            if i_4.isdigit():
                sp_4.append(int(i_4))
        # объединение строк
        reiting = int(''.join(map(str, sp_4)))
        # добавляет в список
        list_1.append(reiting)
    except:
        try:
            reiting = \
                kartochka.find_all("div", recursive=False)[1].div.find_all("div", recursive=False)[2].find_all("span",
                                                                                                               recursive=False)[
                    0].span.text
            # делает из текста список с числами
            sp_4 = []
            for i_4 in reiting:
                if i_4.isdigit():
                    sp_4.append(int(i_4))
            # объединение строк
            reiting = int(''.join(map(str, sp_4)))
            # добавляет в список
            list_1.append(reiting)
        except:
            reiting = "НЕТ РЕЙТИНГА"
            list_1.append(reiting)
    """ОСТАЛОСЬ ТОВАРА ШТ"""
    try:
        ostatok = kartochka.find_all("div", recursive=False)[2].find_all("div", recursive=False)[1].span.text
        list_1.append(ostatok)
    except:
        ostatok = "НЕТ"
        list_1.append(ostatok)
    """ЯРЛЫКИ  (распродажа,цена что надо,рассрочка)"""
    try:
        yarlik_1 = kartochka.div.a.div.section.find_all("div", recursive=False)[0].div.div.text
        list_1.append(yarlik_1)
    except:
        yarlik_1 = "..."
        list_1.append(yarlik_1)
    try:
        yarlik_2 = kartochka.div.a.div.section.find_all("div", recursive=False)[1].div.div.text
        list_1.append(yarlik_2)
    except:
        yarlik_2 = "..."
        list_1.append(yarlik_2)
    """ПРЕМИУМ АКАУНТ"""
    try:
        premium_akaunt = kartochka.find_all("div", recursive=False)[2].find_all("div", recursive=False)[
            2].div.div.span.svg.path
        print(premium_akaunt)
        premium = "ПРЕМИУМ"
        list_1.append(premium)
    except:
        premium_akaunt = "..."
        list_1.append(premium_akaunt)
    """ДАТА ПОЛУЧЕНИЯ"""
    try:
        data_poluchenia = \
            kartochka.find_all("div", recursive=False)[2].find_all("div", recursive=False)[2].div.div.button.find_all(
                "div",
                recursive=False)[
                0].div.text
        try:
            # Разделение текстовой строки на число и название месяца
            day, month_name = data_poluchenia.split()
            # Получение числового значения месяца из словаря
            month_number = month_dict.get(month_name)
            # Создание объекта даты
            date_obj = datetime(datetime.now().year, month_number, int(day))
            data_razniza = date_obj - datetime.now()
            list_1.append(data_razniza.days)
        except:
            list_1.append(data_poluchenia)
    except:
        list_1.append("НЕ ЯСНО")
    """ССЫЛКА НА КАРТОЧКУ"""
    ssilka = kartochka.div.a.get('href')
    ssilka = "https://www.ozon.ru" + ssilka
    list_1.append(ssilka)


def avaria(list_1):
    opisanie = "ОШИБКА"
    list_1.append(opisanie)
    zena = "ОШИБКА"
    list_1.append(zena)
    zena_do_skidki = "ОШИБКА"
    list_1.append(zena_do_skidki)
    otzivi = "ОШИБКА"
    list_1.append(otzivi)
    reiting = "ОШИБКА"
    list_1.append(reiting)
    ostatok = "ОШИБКА"
    list_1.append(ostatok)
    yarlik_1 = "ОШИБКА"
    list_1.append(yarlik_1)
    yarlik_2 = "ОШИБКА"
    list_1.append(yarlik_2)
    premium_akaunt = "ОШИБКА"
    list_1.append(premium_akaunt)
    data_poluchenia = "ОШИБКА"
    list_1.append(data_poluchenia)


def ozon(straniz_ozon):
    """ОБОБЩЕНАЯ ФУНКЦИЯ"""
    # указать до какой странице парсить
    for text in texti:
        try:
            pusk(text=text)
            i = 2
            '''УКАЗАТЬ СКОЛЬКО СТРАНИЦ ПРОХОДИТЬ'''
            while i <= straniz_ozon:
                next_page()
                time.sleep(a)
                i = i + 1
            time.sleep(a)
        except:
            print("В ПОИСКЕ ОЗОН НЕ ТАК МНОГО СТРАНИЦ")

"""___________________ОЗОН КОНЕЦ____________________"""
"""___________________ВЕЛДБЕРИЗ НАЧАЛО____________________"""


def pusk_wb(text_wb):
    """ЗАХОДИТ НА ВЕЛДБЕРИС"""
    driver.get(url_wb)
    time.sleep(wb_t)
    Izmenenie2(Nazvanie_operazii="ВНОСИТ НАИМЕНОВАНИЕ ПОИСКА   ", diapozon_dannich='АНАЛИЗ ВЕЛДБЕРИС!A1',
               znachenie=[[text_wb]])
    time.sleep(wb_t)
    # Вводит текст
    driver.find_element(By.ID, "searchInput").send_keys(text_wb, Keys.ENTER)
    time.sleep(wb_t)
    vniz_perehod_wb()
    time.sleep(wb_t)
    # НАЧИНАЕТ ПАРСИТЬ ЭЛЕМЕНТЫ
    parsing_wb()
    # Следующая страница
    driver.find_element(By.XPATH, '//a[text()="Следующая страница"]').click()
    time.sleep(wb_t)


def vniz_perehod_wb():
    """ПЕРЕХОДИТ ВНИЗ СТРАНИЦ И ВОЗВРАЩАЕТСЯ НА СЛЕДУЮЩЮЮ СТРАНИЦУ"""
    time.sleep(wb_t)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(wb_t * 2)
    driver.execute_script("window.scrollBy(0, -1000);")
    time.sleep(wb_t * 2)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(wb_t * 2)
    driver.execute_script("window.scrollBy(0, -1000);")
    time.sleep(wb_t * 2)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(wb_t)
    driver.execute_script("window.scrollBy(0, -1000);")
    time.sleep(wb_t)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(wb_t * 2)
    driver.execute_script("window.scrollBy(0, -1000);")
    time.sleep(wb_t * 2)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(wb_t)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(wb_t)
    driver.execute_script("window.scrollBy(0, -600);")
    time.sleep(wb_t)


def next_page_wb():
    """СЛЕДУЮЩАЯ СТРАНИЦА"""
    vniz_perehod_wb()
    time.sleep(wb_t)
    parsing_wb()
    # Следующая страница
    driver.find_element(By.XPATH, '//a[text()="Следующая страница"]').click()
    time.sleep(wb_t)


def parsing_wb():
    """ФУНКЦИЯ ПАРСИНГА"""
    # Получение исходного кода страницы Инициализация Beautiful Soup
    soup_wb = BeautifulSoup(driver.page_source, 'lxml')
    # Находим нужный нам html объект по тегу и его id - там хранятся данные о товарах
    items_body_wb = soup_wb.find('div', 'product-card-list')
    for kartochka_wb in items_body_wb:
        """ПОЛУЧАЕМ КАРТОЧКУ ТОВАРА"""
        # Пропускает только теги article с помощью .name
        if kartochka_wb.name == 'article':  # isinstance(kartochka_wb, Tag) and
            list_1_wb = []
            """ОПИСАНИЕ ТОВАРА"""
            try:
                opisanie_wb = \
                    kartochka_wb.div.find_all("div", recursive=False)[2].h2.find_all("span", recursive=False)[
                        1].get_text(strip=True)[1:]
                list_1_wb.append(opisanie_wb)
            except:
                opisanie_wb = "..."
                list_1_wb.append(opisanie_wb)
            """ЦЕНА ПОСЛЕ"""
            try:
                zena_posle_wb_int = \
                    kartochka_wb.div.find_all("div", recursive=False)[2].p.span.ins.get_text(strip=True).replace("\xa0",
                                                                                                                 "").replace(
                        "₽", "")  # Заменяем \xa0; на пустоту, ₽ на пустоту и удаляем пробелы
                zena_posle_wb = int(zena_posle_wb_int)
                list_1_wb.append(zena_posle_wb)
            except:
                zena_posle_wb = "..."
                list_1_wb.append(zena_posle_wb)
            # """ЦЕНА ДО"""
            # zena_do_wb = \
            #     kartochka_wb.div.find_all("div", recursive=False)[2].p.span.get_text(strip=True).replace("\xa0","₽", "")  # Заменяем \xa0; на пустоту, ₽ на пустоту и удаляем пробелы
            # list_1_wb.append(zena_do_wb)
            """ФИРМА ТОВАРА"""
            try:
                firma_wb = \
                    kartochka_wb.div.find_all("div", recursive=False)[2].h2.find_all("span", recursive=False)[
                        0].get_text(
                        strip=True)
                list_1_wb.append(firma_wb)
            except:
                firma_wb = "..."
                list_1_wb.append(firma_wb)
            """ОТЗЫВЫ"""
            try:
                otzovi_wb = \
                    kartochka_wb.div.find_all("div", recursive=False)[3].p.find_all("span", recursive=False)[
                        1].get_text(strip=True)
                # # Удаляем слова "оценка", "оценки", "оценок"
                # otzovi_wb_1 = re.sub(r'\bоценк[аи]\b', '', otzovi_wb)
                # otzovi_wb_2 = re.sub(r'\bоценок\b', '', otzovi_wb_1)
                # otzovi_wb_3 = otzovi_wb_2.replace('\xa0', '').strip()
                # otzovi_wb_4 = int(otzovi_wb_3)
                # Преобразуем в нормальное число
                # Удаляем все нецифровые символы
                chislo_bez_probelov = re.sub(r'\D', '', otzovi_wb)
                # Преобразуем строку в целое число
                otzovi_wb_4 = int(chislo_bez_probelov)

                list_1_wb.append(otzovi_wb_4)
            except:
                otzovi_wb_4 = "..."
                list_1_wb.append(otzovi_wb_4)
            """РЕЙТИНГ"""
            try:
                zvezdi_wb = \
                    kartochka_wb.div.find_all("div", recursive=False)[3].p.find_all("span", recursive=False)[
                        0].get_text(strip=True)
                list_1_wb.append(zvezdi_wb)
            except:
                zvezdi_wb = "..."
                list_1_wb.append(zvezdi_wb)
            """ОСТАТОК"""
            try:
                ostatok_wb = kartochka_wb.div.find_all("div", recursive=False)[-1].div.div.text
                print(ostatok_wb)
                list_1_wb.append(ostatok_wb)
            except:
                ostatok_wb = "..."
                list_1_wb.append(ostatok_wb)
            """ЯРЛЫК 1"""
            try:
                yarlik_1_wb = \
                    kartochka_wb.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[2].find_all(
                        "p",
                        recursive=False)[
                        0].text
                list_1_wb.append(yarlik_1_wb)
            except:
                ostatok_wb = "..."
                list_1_wb.append(ostatok_wb)
            """ЯРЛЫК 2"""
            try:
                yarlik_2_wb = \
                    kartochka_wb.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[2].find_all(
                        "p", recursive=False)[1].text
                list_1_wb.append(yarlik_2_wb)
            except:
                ostatok_wb = "..."
                list_1_wb.append(ostatok_wb)
            """ЯРЛЫК 3"""
            try:
                yarlik_3_wb = \
                    kartochka_wb.div.find_all("div", recursive=False)[0].find_all("div", recursive=False)[2].find_all(
                        "p", recursive=False)[2].text
                list_1_wb.append(yarlik_3_wb)
            except:
                ostatok_wb = "..."
                list_1_wb.append(ostatok_wb)
            """ДОСТАВКА"""
            try:
                dostavka_wb = \
                    kartochka_wb.div.find_all("div", recursive=False)[3].find_all("p", recursive=False)[-1].a.text
                list_1_wb.append(dostavka_wb)
            except:
                dostavka_wb = "..."
                list_1_wb.append(dostavka_wb)
            """ССЫЛКА"""
            try:
                ssika_wb = \
                    kartochka_wb.div.a.get('href')
                # ssilka_itog = "https://www.wildberries.ru/" + ssika_wb
                list_1_wb.append(ssika_wb)
            except:
                ssika_wb = "..."
                list_1_wb.append(ssika_wb)

            """ДОБАВЛЕНИЕ В ТАБЛИЦУ"""
            # list_2.append(list_1)
            Dobavlenie2(Nazvanie_operazii='ДОБАВЛЯЕМ В ТАБЛИЦУ', diapozon_dannich='АНАЛИЗ ВЕЛДБЕРИС!A2',
                        znachenie=[list_1_wb])


def weldberies(straniz):
    """ОБОБЩЕНАЯ ФУНКЦИЯ"""
    # указать до какой странице парсить
    for text_wb in texti:
        try:
            pusk_wb(text_wb=text_wb)
            time.sleep(wb_t)
            i = 2
            '''УКАЗАТЬ СКОЛЬКО СТРАНИЦ ПРОХОДИТЬ'''
            while i <= straniz:
                next_page_wb()
                time.sleep(wb_t)
                i = i + 1
        except:
            print("В ПОИСКЕ ВЕЛДБЕРИС НЕ ТАК МНОГО СТРАНИЦ")


'''___________________ВАЛБЕРИС КОНЕЦ   _______________________________'''
'''___________________ЯНДЕКС ВОРДСТАТ НАЧАЛО___________________________'''


def vordstat(text_vordst):
    """ЗАХОДИТ НА ЯНДЕКС ВОРДСТАТ ПОДСТАВЛЯЕТ КУКИ,ПАРСИТ И ЗАПИСЫВАЕТ В ГУГЛ ТАБЛИЦУ"""
    driver.get('https://wordstat.yandex.ru')
    time.sleep(a)
    time.sleep(a)
    # Подставляет куки
    driver.delete_all_cookies()
    time.sleep(a)
    cookies = pickle.load(open(os.getcwd() + "kyki_yandex.pcl", 'rb'))
    for cookie in cookies:
        driver.add_cookie(cookie)
    print('20 сек подожди еще')
    time.sleep(a)
    driver.refresh()
    time.sleep(a)
    # Убирает всплывающее окно
    try:
        driver.find_element(By.XPATH, "/html/body/div[1]/div[2]/div/div[2]/div/div[2]/div/button[2]").click()
        # driver.find_element(By.CSS_SELECTOR, '[data-lego="react"]').click()
        # driver.find_element(By.CLASS_NAME, 'Button2 Button2_view_action Button2_size_s modal-alert__close').click()
        # driver.find_element(By.XPATH, "//span[contains(text(), 'Хорошо')]").click()
    except:
        print("Не убрал окно")
    time.sleep(a)
    driver.find_element(By.CSS_SELECTOR, '[type="text"]').send_keys(text_vordst, Keys.ENTER)
    time.sleep(10)
    driver.implicitly_wait(10)
    driver.execute_script("window.scrollBy(0, 200);")
    time.sleep(a)
    driver.implicitly_wait(10)
    time.sleep(a)
    # Переходим на топы запросов
    #driver.implicitly_wait(10)
    driver.find_element(By.XPATH, "//span[contains(text(), 'Топы запросов')]").click()
    # Остаемся в Популярных  ______________________________________
    # Делаем суп
    # Получение исходного кода страницы Инициализация Beautiful Soup
    cyp = BeautifulSoup(driver.page_source, 'lxml')
    # Находим нужный нам html объект по тегу и его id - там хранятся данные о товарах
    ite_popularnie = cyp.find('tbody', role='rowgroup')
    for stroka in ite_popularnie:
        formulirovka = stroka.td.a.text
        # print(formulirovka)
        yandex_w = []
        yandex_w1 = []
        yandex_w1.append(formulirovka)
        zaprosi = stroka.find_all("td", recursive=False)[1].text
        # print(zaprosi)
        yandex_w1.append(zaprosi)
        yandex_w.append(yandex_w1)
        Dobavlenie2(Nazvanie_operazii='ДОБАВЛЯЕМ В ТАБЛИЦУ', diapozon_dannich='ЯНДЕКС ВОРДСТАТ!A3:A',
                    znachenie=yandex_w)
    time.sleep(a)
    # Переходим в Похожие  __________________________________________
    try:
        driver.implicitly_wait(10)
        driver.find_element(By.XPATH,'/html/body/div[1]/div[2]/div/div[2]/div/div[3]/div[1]/div/div[1]/div[1]/span/label[2]/input').click()
        time.sleep(a)
    except:
        print('НЕ ПЕРЕШЕЛ В ПОХОЖИЕ')
    # Получение исходного кода страницы Инициализация Beautiful Soup
    cyp_2 = BeautifulSoup(driver.page_source, 'lxml')
    time.sleep(a)
    ite_pochzie = cyp_2.find('tbody', role='rowgroup')
    for stroka_pochzie in ite_pochzie:
        formulirovka_pochzie = stroka_pochzie.td.a.text
        # print(formulirovka)
        yandex_w_pochzie = []
        yandex_w1_pochzie = []
        yandex_w1_pochzie.append(formulirovka_pochzie)
        zaprosi_pochzie = stroka_pochzie.find_all("td", recursive=False)[1].text
        # print(zaprosi)
        yandex_w1_pochzie.append(zaprosi_pochzie)
        yandex_w_pochzie.append(yandex_w1_pochzie)
        Dobavlenie2(Nazvanie_operazii='ДОБАВЛЯЕМ В ТАБЛИЦУ', diapozon_dannich='ЯНДЕКС ВОРДСТАТ!D3:D',
                    znachenie=yandex_w_pochzie)

    # Переходим в Динамику и делаем скриншот
    time.sleep(a)
    driver.find_element(By.XPATH, "//span[contains(text(), 'Динамика')]").click()
    driver.implicitly_wait(10)
    # driver.execute_script("window.scrollBy(0, 200);")
    time.sleep(a)
    driver.implicitly_wait(10)
    # Делает скиншот и сохраняет на рабочий стол
    driver.save_screenshot(f"G:\\Мой диск\\foto_wordstat\\{text_vordst}yandex.png")
    time.sleep(a)
    # удаляет фото
    # os.remove('C:\\Users\\Семен\\Desktop\\VORDSTAT.png')
    time.sleep(a)

    # Izmenenie2(Nazvanie_operazii="ВНОСИТ НАИМЕНОВАНИЕ ПОИСКА   ", diapozon_dannich='АНАЛИЗ ОЗОН!A1', znachenie=[[text]])
    # time.sleep(a)
    # driver.find_element(By.XPATH, '//button[text()="Обновить"]').click()


def vordstat_pusk():
    """ОБОБЩЕНАЯ ФУНКЦИЯ ВОРДСТАТ"""
    for text_vordst in texti:
        # vordstat(text_vordst=text_vordst)
        try:
            vordstat(text_vordst=text_vordst)
        except:
            print("В ЯНДЕКС ВОРДСТАТ КАПЧА!!!чТО ТО ДЕЛАЙ С ЭТИМ!!!")


'''___________________ЯНДЕКС ВОРДСТАТ КОНЕЦ___________________________'''
'''___________________РАБОТА ПО УДАЛЕНИЮ НЕ НУЖНОГО___________________________'''
def sobiraet_slivki(Nazvanie_lista, glubina_zapisi):
    """ДЕЛАЕТ РАБОТУ ПО УДАЛЕНИЮ НЕ НУЖНОГО,ДОСОБИРАНИЯ ИНФЫ,СОРТИРОВКИ - СОБИРАЕТ СЛИВКИ"""
    """Nazvanie_lista - название листа инфы; glubina_zapisi - вложенность глубина строк внесения в сливки"""
    """УДАЛЯЕТ СТРОКИ С ОШИБКОЙ,НЕТ ОТЗЫВОВ ЗАМЕНЯЕТ НА 7 НУЖНО ДОРАБАТЫВАТЬ"""
    mas = Read_massiv_stroki2(Nazvanie_operazii='', range=f'{Nazvanie_lista}!A2:L')
    m = 1
    for values in mas:
        m = m + 1
        try:
            if values[3] == 'ОШИБКА':
                Delete_diapoz2(diapozon_dannich=f'{Nazvanie_lista}!A{m}:L{m}')
            elif values[3] == 'НЕТ ОТЗЫВОВ':  # Для озон
                Delete_diapoz2(diapozon_dannich=f'{Nazvanie_lista}!A{m}:L{m}')
                #Izmenenie2(Nazvanie_operazii='q', diapozon_dannich=f'{Nazvanie_lista}!D{m}', znachenie=[[7]])
            elif values[3] == '...':  # Для валдберис
                Delete_diapoz2(diapozon_dannich=f'{Nazvanie_lista}!A{m}:L{m}')
                # Izmenenie2(Nazvanie_operazii='q', diapozon_dannich=f'{Nazvanie_lista}!D{m}', znachenie=[[3]])
                # Izmenenie2(Nazvanie_operazii='q', diapozon_dannich=f'{Nazvanie_lista}!A{m}',
                #            znachenie=[["СПАРСИТЬ НАЗВАНИЕ"]])
            else:
                pass
        except:
            pass
    """КОД СОРТИРУЕТ ПО (НАЗВАНИЯ 0 И ОТЗЫВЫ 3 ДЛЯ ОЗОН) ДАЛЬШЕ (ЦЕНА 1 И ФИРМА2 ВАЙЛДБЕРИС)"""
    mas_otredactirovanii = Read_massiv_stroki2(Nazvanie_operazii='', range=f'{Nazvanie_lista}!A2:K')
    try:
        mas_otredactirovanii.sort(key=lambda x: int(x[3]) if len(x) > 3 and x[3] else 0,
                                  reverse=True)  # пропускаем пустые строки
    except:
        pass
    filtered_data = []  # Создаем новый список
    prev_values = set()  # Создаем множество для отслеживания предыдущих значений на позициях 0 и 3
    for sublist in mas_otredactirovanii:
        """УДАЛЯЕТ ПОВТОРЫ ПО 0 И 3 ПОЗИЦИИ СУБ СПИСКА"""
        try:  # Игнорируем пустые строки
            if (sublist[0], sublist[3]) not in prev_values:  # Проверяем, были ли уже такие значения на позициях 0 и 3
                filtered_data.append(sublist)  # Если нет, добавляем подсписок в результат
                prev_values.add(
                    (sublist[0], sublist[3]))  # Добавляем значения на позициях 0 и 3 в множество предыдущих значений
        except:
            pass
    filtered_data2 = []  # Создаем новый список
    prev_values2 = set()  # Создаем множество для отслеживания предыдущих значений на позициях 0 и 3
    for sublist2 in filtered_data:
        """УДАЛЯЕТ ПОВТОРЫ ПО 2 И 3 ПОЗИЦИИ СУБ СПИСКА"""
        try:  # Игнорируем пустые строки
            if (
            sublist2[1], sublist2[2]) not in prev_values2:  # Проверяем, были ли уже такие значения на позициях 2 и 3
                filtered_data2.append(sublist2)  # Если нет, добавляем подсписок2 в результат
                prev_values2.add(
                    (sublist2[1], sublist2[2]))  # Добавляем значения на позициях 2 и 3 в множество предыдущих значений
        except:
            pass
    Delete_diapoz2(diapozon_dannich=f'{Nazvanie_lista}!A2:L')
    for spisok_gotovii in filtered_data2:
        Dobavlenie2(Nazvanie_operazii='ДОБАВИМ ЯЧЕЙКИ', diapozon_dannich=f'{Nazvanie_lista}!A2:K',
                    znachenie=[spisok_gotovii])
    """СЧИТЫВАЕТ НУЖНОЕ КОЛ-ВО СТРОК ДОБАВЛЯЕТ ДАТУ И ЗАПИСЫВАЕТ СЛИВКИ В СЛИВКИ ДЛЯ ПАРСЕРА"""
    mas_otredactirovanii3 = Read_massiv_stroki2(Nazvanie_operazii='', range=f'{Nazvanie_lista}!A2:{glubina_zapisi}')
    for slivki in mas_otredactirovanii3:
        today = datetime.now()
        formatted_date = today.strftime("%d.%m.%Y")
        slivki.insert(0, formatted_date)
        slivki.insert(1, 'zzz')
        Dobavlenie2(Nazvanie_operazii='ДОБАВИМ ЯЧЕЙКИ', diapozon_dannich='СЛИВКИ ИЗ ПАРСЕРОВ!A2:M', znachenie=[slivki])
    # Delete_diapoz2(diapozon_dannich=f'{Nazvanie_lista}!A2:L') # удаляем диапозон

    """ФОРМИРУЕТ БОЛЕЕ ПРОДВИНУТОЕ ЗАДАНИЕ ДЛЯ ПАРСЕРА С УЧЕТОМ ВОРДСТАТА"""
    massiv_popularnie = Read_massiv_stroki2(Nazvanie_operazii='', range=f'ЯНДЕКС ВОРДСТАТ!A3:A13')
    massiv_pohozie = Read_massiv_stroki2(Nazvanie_operazii='', range=f'ЯНДЕКС ВОРДСТАТ!D3:D13')
    for massiv_pohoz in massiv_pohozie:
        massiv_popularnie.append(massiv_pohoz)
    unique_massiv_popularnie = [list(t) for t in {tuple(sublist) for sublist in massiv_popularnie}]
    Dobavlenie2(Nazvanie_operazii='ДОБАВИМ ЯЧЕЙКИ', diapozon_dannich='Задание для парсера!A2', znachenie=unique_massiv_popularnie)
    Delete_diapoz2(diapozon_dannich=f'ЯНДЕКС ВОРДСТАТ!A3:L') # удаляем диапозон

'''___________________РАБОТА ПО УДАЛЕНИЮ НЕ НУЖНОГО КОНЕЦ___________________________'''


if __name__ == "__main__":
    formiruet_zadanie(kol_strok=40)  #Вложенность читаемых строк
    ozon(straniz_ozon=3)  #Вложенность страниц
    driver.execute_script("window.open('about:blank', 'new tab')")  # ОТКРЫВАЕТ НОВУЮ ВКЛАДКУ
    time.sleep(a)
    driver.switch_to.window(driver.window_handles[1])  # АКТИВИРУЕТ НОВУЮ ВКЛАДКУ
    time.sleep(a)
    weldberies(straniz=3)   #Вложенность страниц
    driver.execute_script("window.open('about:blank', 'new tab')")  # ОТКРЫВАЕТ НОВУЮ ВКЛАДКУ
    time.sleep(a)
    driver.switch_to.window(driver.window_handles[1])  # АКТИВИРУЕТ НОВУЮ ВКЛАДКУ
    time.sleep(a)
    vordstat_pusk()
    driver.close()
    driver.quit()
    sobiraet_slivki(Nazvanie_lista='АНАЛИЗ ОЗОН', glubina_zapisi=20)
    sobiraet_slivki(Nazvanie_lista='АНАЛИЗ ВЕЛДБЕРИС', glubina_zapisi=20)