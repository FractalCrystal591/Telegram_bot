
import markdown


text = """
### Telegram-бот: Случайные пользователи и шутки
Предоставляет случайные и произвольные данные о пользователях и шутки, с возможностью фильтрации и поиска по дате.


### Как пользоваться
1. Запустите бота с помощью команды `/start`.
2. Наберите `/` — появится список доступных команд.
3. Выберите нужную команду, следуя подсказкам бота.
4. Бот выполнит запрос к соответствующему API и отобразит результат.


---

## Пользовательские команды

| Команда         | Описание |
|-----------------|----------|
| `/random_user`  | Получить случайного пользователя из [Random User API](https://randomuser.me). |
| `/random_joke`  | Получить случайную шутку из [Official Joke API](https://official-joke-api.appspot.com/). |
| `/custom_user`  | Получить одного или нескольких пользователей по параметрам. Требуется ввести: количество пользователей, пол (`male` или `female`), национальность (`us`, `gb`, `fr`, `de`, `ru`)
| `/users_by_date` | Выбрать дату с помощью календаря и получить пользователей, добавленных в этот день. |
| `/jokes_by_date` | То же самое, но для шуток. |

---

## Стандартные команды

| Команда   | Описание |
|-----------|----------|
| `/start`  | Запускает бота. |
| `/help`   | Показывает это справочное сообщение. |

---

## Дополнительно

- Все полученные пользователи и шутки сохраняются в базу данных SQLite.
- Для удобства реализована **пагинация** при просмотре списка пользователей/шуток.
- Поиск по дате выполнен с помощью календаря — выбор осуществляется прямо в интерфейсе Telegram.

---

## Для запуска, используется:

- Python 3
- [pyTelegramBotAPI (telebot)](https://github.com/eternnoir/pyTelegramBotAPI)
- SQLite + Peewee ORM
- Random User API
- Official Joke API
- Telegram Inline-кнопки и календарь

---

## Примеры взаимодействия

```/custom_user```
> Введите количество пользователей: 2  
> Введите пол (M / F): F  
> Введите национальность: us  

---

> Title - Ms  
> First Name - Arianna  
> Last Name - Mendoza  
> Full Name - Ms Arianna Mendoza  
> Gender - female  
> Nationality - US  
> Date of birth 1965-05-06T16:10:27.937Z  
> Age - 60  

> Street: Cherry St 3917  
> City - Riverside  
> State - Georgia  
> Country - United States  
> Postcode - 49284  

> Email - arianna.mendoza@example.com  

> Registered  
> Date - 2008-11-21T16:00:22.516Z  

> Phone - (342) 936-5039  
> Cell - (507) 231-6553  
> Latitude: 15.9409  
> Longitude: -155.1917  

> Timezone: +8:00  
> Description: Beijing, Perth, Singapore, Hong Kong  


> Photo - https://randomuser.me/api/portraits/women/25.jpg  

> Title - Miss  
> First Name - June  
> Last Name - Sanchez  
> Full Name - Miss June Sanchez  
> Gender - female  
> Nationality - US  
> Date of birth 1968-11-04T21:00:38.458Z  
> Age - 56  

> Street: W Belt Line Rd 4479  
> City - Utica  
> State - California  
> Country - United States  
> Postcode - 48437  

> Email - june.sanchez@example.com  

> Registered  
> Date - 2016-10-19T14:25:31.391Z  

> Phone - (717) 211-6262  
> Cell - (201) 960-0158  
> Latitude: -23.7963  
> Longitude: 175.0297  

> Timezone: +8:00  
> Description: Beijing, Perth, Singapore, Hong Kong  


> Photo - https://randomuser.me/api/portraits/women/91.jpg    

```/random_joke```

> Why did the golfer bring two pairs of pants?    
> In case he got a hole in one.    

"""

text = markdown.markdown(text, extensions=["extra"])

with open("README.md", "w") as w:
    w.write(text)