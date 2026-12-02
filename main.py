import datetime as dt


class Record:
    def __init__(self, amount, comment, date=''):
        self.amount = amount
        #Запись if-else в несколько строк с переносами очень сложно читать
        self.date = ( 
            dt.datetime.now().date() if
            not
            date else dt.datetime.strptime(date, '%d.%m.%Y').date())
        self.comment = comment


class Calculator:
    def __init__(self, limit):
        self.limit = limit
        self.records = []

    def add_record(self, record):
        self.records.append(record)
#Квадратные скобки [ ] внутри sum() заставляют Python сначала создавать целый список в памяти, а потом его складывать. Лучше убрать квадратные скобки, оставив просто круглые — так программа будет работать быстрее
    def get_today_stats(self):
        return sum([rec.amount for rec in self.records if rec.date == dt.datetime.now().date()])
#Вызов dt.datetime.now().date() срабатывает на каждом шаге цикла. Вынесите получение сегодняшней даты в отдельную переменную до цикла
    def get_week_stats(self): #Здесь та же ситуация с квадратными скобками — их лучше убрать внутри sum(), чтобы не создавать лишний список
        today = dt.datetime.now().date()
        return sum([rec.amount for rec in self.records if 7 > (today - rec.date).days >= 0])

#Переменная x — не самое удачное название. Лучше назвать её понятнее, например calories_remained (остаток калорий)
class CaloriesCalculator(Calculator):
    def get_calories_remained(self):  # Получает остаток калорий на сегодня
        x = self.limit - self.get_today_stats()
        if x > 0:
            return f'Сегодня можно съесть что-нибудь' \
                   f' ещё, но с общей калорийностью не более {x} кКал'
        else: #Слово else здесь лишнее. Если условие x > 0 не выполнилось, то программа и так пойдёт дальше. Можно просто написать return 'Хватит есть!' без else
            return ('Хватит есть!')

#Писать float(60) необязательно, можно сразу написать 60.0. И ещё: передавать курсы валют в аргументах метода — плохая идея,
#лучше брать их прямо из класса через self
class CashCalculator(Calculator):
    USD_RATE = float(60)  # Курс доллар США.
    EURO_RATE = float(70)  # Курс Евро.

    def get_today_cash_remained(self, currency,
                                USD_RATE=USD_RATE, EURO_RATE=EURO_RATE):
        cash_remained = self.limit - self.get_today_stats()
#Название переменной d ни о чём не говорит. Лучше назвать её currencies или rates (курсы валют)
        d = {'usd': (USD_RATE, 'USD'), 'eur': (EURO_RATE, 'Euro'), 'rub': (1.0, 'руб')}

        rate = d.get(currency)
        if rate is None:
            return f'Неизвестная валюта {currency}'
#Вы перезаписываете переменную cash_remained (меняете рубли на доллары/евро). Из-за этого вы теряете исходную сумму
#Лучше создайте новую переменную, например converted_cash
        cash_remained /= rate[0]
        currency_type = d.get(currency)[1]
#Вы уже достали нужный курс в переменную rate. Не нужно снова лезть в словарь d. Просто напишите currency_type = rate[1]
        if cash_remained > 0:
            return (
                f'На сегодня осталось {round(cash_remained, 2)} '
                f'{currency_type}'
            )
        elif cash_remained == 0:
            return 'Денег нет, держись'
        elif cash_remained < 0:
#Условие elif cash_remained < 0: можно заменить просто на else:
            return 'Денег нет, держись:' \
                   ' твой долг - {0:.2f} {1}'.format(-cash_remained,
                                                     currency_type)
#Этот метод вызывает родительский метод super().get_week_stats(), но ничего не возвращает (то есть возвращает None). Нужно добавить слово return перед super()
    def get_week_stats(self):
        super().get_week_stats()
