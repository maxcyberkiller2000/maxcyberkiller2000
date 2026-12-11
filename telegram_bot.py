import telebot
import json
import os
from dotenv import load_dotenv

# Загружаем настройки бота и его сохраненные данные
load_dotenv(os.path.join(os.path.dirname(__file__), "token.env"))
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не найден BOT_TOKEN в token.env")

# Общие данные бота: список фильмов и контакты в формате {"имя": ["номер телефона", ...]}
my_data = {"films": [], "phone": {}}
try:
    with open("films.json", "r", encoding="utf-8") as file:
        my_data = json.load(file)
except FileNotFoundError:
    print("Файл не создан, берем пустые данные")

# Старый формат хранил один номер строкой. Преобразуем его в список,
# чтобы старые контакты работали с новым форматом нескольких номеров
for contact_name, numbers in my_data["phone"].items():
    if isinstance(numbers, str):
        my_data["phone"][contact_name] = [numbers]

# Записывает данные в файл films.json в JSON формате с отступами и без символов ASCII
def save_data(data,):
    with open("films.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


# Создаем объект бота с токеном из переменной окружения
bot = telebot.TeleBot(TOKEN)

# Множество ID чатов, где бот временно остановлен.
# Оно хранится в памяти и очищается при перезапуске программы.
stopped_chats = set()


def is_paused_chat(message):
    # Проверяет, находится ли чат в списке остановленных чатов
    if message.chat.id not in stopped_chats:
        return False

    text = message.text or ""
    command = text.split(maxsplit=1)[0].split("@")[0].lower() if text else ""
    return command != "/start"


@bot.message_handler(func=is_paused_chat)
def ignore_paused_chat(message):
    # Игнорировать сообщения из остановленных чатов, кроме команды /start
    return


# Команда /del_phone имя удаляет контакт вместе со всеми его номерами
@bot.message_handler(commands =["del_phone"])
def del_phone(message):
    #Удалить контакт по точному имени
    parts = message.text.split(maxsplit = 1)
    if len(parts) != 2:
        bot.send_message(message.chat.id, "Напиши так: /del_phone имя_контакта")
        return

    name_to_delete = parts[1]
    if name_to_delete in my_data["phone"]:
        del my_data["phone"][name_to_delete]
        save_data(my_data)
        bot.send_message(message.chat.id, f"Контакт {name_to_delete} удален.")
    else:
        bot.send_message(message.chat.id, f"Контакт с именем {name_to_delete} не найден.")

# Команда /find имя ищет контакты, в имени которых есть указанная часть
@bot.message_handler(commands = ["find"] )
def find_phone(message):
    #Найти контакты по части имени без учета регистра
    parts = message.text.split(maxsplit = 1)
    if len(parts) != 2:
        bot.send_message(message.chat.id, "Напиши так: /find имя_контакта")
        return

    name_to_find = parts[1]
    found_contacts = {
        name: numbers
        for name, numbers in my_data["phone"].items()
        if name_to_find.lower() in name.lower()
    }
    if found_contacts:
        contacts_list = "\n".join(
            f"{name} - {', '.join(numbers)}"
            for name, numbers in found_contacts.items()
        )
        bot.send_message(message.chat.id, f"Найденные контакты:\n{contacts_list}")
    else:
        bot.send_message(message.chat.id, f"Контакт с именем {name_to_find} не найден.")
# Команда /phone показывает все сохраненные контакты и их номера.
@bot.message_handler(commands = ["phone"])
def show_phone(message):
    #Отправить пользователю список контактов.
    if not my_data["phone"]:
        bot.send_message(message.chat.id, "Список контактов пуст. Добавьте контакт с помощью команды /add_phone имя номер_телефона.")
    else:
        contacts = []
        for index, (name, numbers) in enumerate(sorted(my_data["phone"].items()), start=1):
            display_name = f"Контакт {index}" if name.lstrip("-").isdigit() else name
            contacts.append(f"{display_name} - {', '.join(numbers)}")
        bot.send_message(message.chat.id, f"Текущий список контактов:\n" + "\n".join(contacts))
# Команда /add_phone имя номер добавляет номер к контакту.
# Последнее слово команды считается номером, остальные слова — именем.
@bot.message_handler(commands = ["add_phone"])
def set_phone(message):
    #Добавить номер к контакту, не заменяя другие номера с тем же именем.
    parts = message.text.split(maxsplit = 1)
    if len(parts) != 2:
        bot.send_message(message.chat.id, "Напиши так: /add_phone имя номер_телефона")
        return

    contact = parts[1].rsplit(maxsplit=1)
    if len(contact) != 2:
        bot.send_message(message.chat.id, "Напиши так: /add_phone имя номер_телефона")
        return

    name, phone_number = contact
    if not name.replace(" ", "").replace("-", "").isalpha():
        bot.send_message(message.chat.id, "Имя контакта должно содержать только буквы, пробелы и дефис.")
        return
    if not phone_number.replace("+", "").replace("-", "").isdigit():
        bot.send_message(message.chat.id, "Номер телефона должен содержать только цифры, плюс и дефис.")
        return
    numbers = my_data["phone"].setdefault(name, [])
    if phone_number in numbers:
        bot.send_message(message.chat.id, f"Номер {phone_number} уже сохранен для контакта {name}.")
        return

    # Добавляем номер, не заменяя другие номера с тем же именем
    numbers.append(phone_number)
    save_data(my_data)
    bot.send_message(message.chat.id, f"Контакт {name} с номером {phone_number} сохранен.")


# Команда /del название удаляет фильм из списка
@bot.message_handler(commands = ["del_films"])
def delete_film(message):
    #Удалить фильм по точному названию
    parts = message.text.split(maxsplit = 1)
    if len(parts) == 2:
        if parts[1] in my_data["films"]:
            my_data["films"].remove(parts[1])
            save_data(my_data)
            bot.send_message(message.chat.id, f"Фильм {parts[1]} удален из списка.")
        else:
            bot.send_message(message.chat.id, f"Фильм {parts[1]} не найден в списке.")
    else:
        bot.send_message(message.chat.id, "Напиши так: /del_films название_фильма")
# Команда /films показывает все фильмы.
@bot.message_handler(commands=["films"])
def show_films(message):
    #Отправить пользователю список фильмов
    if not my_data["films"]:
        bot.send_message(message.chat.id,"Список фильмов пуст. Добавьте фильм с помощью команды /add название_фильма.",)
    else:
        films_list = "\n".join(f"{index}. {film}" for index,film in enumerate(sorted(my_data["films"]), start = 1))
        bot.send_message(message.chat.id, f"Текущий список фильмов:\n{films_list}")
    
# Команда /add_films название добавляет фильм в список
@bot.message_handler(commands=["add_films"])
def add_film(message):
    #Добавить название фильма и сохранить обновленные данные
    parts = message.text.split(maxsplit=1)
    if len(parts) == 2:
        my_data["films"].append(parts[1])
        save_data(my_data)
        bot.send_message(message.chat.id, f"Фильм {parts[1]} добавлен в список.")
    else:
        bot.send_message(message.chat.id, "Напиши так: /add_films название_фильма")

@bot.message_handler(commands=["help"])
def help_command(message):
    # Отправляет пользователю список доступных команд и их описание
    help_text = (
        "Доступные команды:\n"
        "/add_films название_фильма - Добавить фильм в список\n"
        "/del_films название_фильма - Удалить фильм из списка\n"
        "/films - Показать все фильмы\n"
        "/add_phone имя номер_телефона - Добавить контакт с номером\n"
        "/del_phone имя - Удалить контакт и все его номера\n"
        "/find имя - Найти контакты по части имени\n"
        "/phone - Показать все контакты и их номера\n"
        "/start - Включить бота в чате\n"
        "/stop - Приостановить ответы бота в чате\n"
    )
    bot.send_message(message.chat.id, help_text)
# Команда /start снова включает бота для текущего чата
@bot.message_handler(commands=["start"])
def start(message):
    # Убрать чат из списка остановленных и отправить приветствие
    stopped_chats.discard(message.chat.id)
    bot.send_message(
        message.chat.id, "Привет! Я твой помощник для управления списком фильмов и телефонными контактами. Чтобы узнать что я умею, напиши /help."
    )
# Команда /stop приостанавливает ответы бота в текущем чате
@bot.message_handler(commands = ["stop"])
def stop_bot(message):
    # Добавить чат в список остановленных
    stopped_chats.add(message.chat.id)
    bot.send_message(message.chat.id, "Бот приостановлен. Чтобы снова начать, отправьте команду /start.")

# Начать постоянно получать и обрабатывать новые сообщения Telegram
bot.infinity_polling()
