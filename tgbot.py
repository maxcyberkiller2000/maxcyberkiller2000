import telebot

TOKEN = "BOT_TOKEN"
bot = telebot.TeleBot('9140026752:AAHCrRlbF2c3W_Lij7mFTAbrTx7T3q1ZMYw')

# Основная клавиатура
keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.row("1", "2", "3")
keyboard.row("4", "5", "6")
keyboard.row("7", "8", "9")

# Клавиатура для выбора магазина приложений
app_store_keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
app_store_keyboard.row("App Store", "Google Play")


# Обработчик приветствия
@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(
        message,
        "Я первое создание в его коллекции)) .",
        reply_markup=keyboard,
    )


# Обработчик характеристик Classic ПК
@bot.message_handler(func=lambda m: m.text == "Описание комнат(Classic)")
def infopcroom_vip(message):
    reply = (
        "Классические комнаты(Y,F,Q,X,W,R):\n"
        "– Комнаты (Y,F,Q) оснащены 5-ю компьютерами\n\n"
        "– Комнаты (X,W) оснащены 4-мя компьютерами\n\n"
        "– Комната(R) оснащенная 2-мя компьютерами\n\n"
        " Характеристики компьютеров (Classic)\n"
        "– CPU: Intel Core i5-12400F\n– GPU:NVIDIA RTX 4060 TI\n– RAM:Kingston 32 ГБ 3200 МГц\n– Монитор: Philips, FullHD, 240 HZ\n– Клавиатура: ARDOR Gaming Kusarigama\n– Мышь: ARDOR Gaming ULTA\n– Наушники: Logitech G PRO X"
    )
    bot.send_message(message.chat.id, reply, reply_markup=keyboard)


#  Duo ПК
@bot.message_handler(func=lambda m: m.text == "Описание комнат(DUO)")
def infopcroom_duo(message):
    reply = (
        "Комната DUO(L):"
        "Комната DUO оснащена 2-мя компьютерами, сама комната выполнена в белом стиле, и белой переферией\n"
        "– CPU: Intel Core i5-12400F\n– GPU:NVIDIA RTX 5060TI\n– RAM: Kingston 32 ГБ 3200 МГц\n– Монитор: MSI, 2К, 165 HZ\n– Клавиатура: ARDOR Gaming Kusarigama\n– Мышь: ARDOR Gaming ULTA\n– Наушники: Razer BlackShark V2"
    )
    bot.send_message(message.chat.id, reply, reply_markup=keyboard)


#  Trio ПК
@bot.message_handler(func=lambda m: m.text == "Описание комнат(TRIO)")
def infopcroom_trio(message):
    reply = (
        "Комната TRIO(О):\n"
        "Комната оснащена 3-мя компьютерами, в черном стиле, c черной переферией\n\n"
        "Характеристики компьютера\n"
        "– CPU: Intel Core i5-12400F\n– GPU:NVIDIA RTX 5060TI\n– RAM: Kingston 32 ГБ 3200 МГц\n– Монитор: MSI, 2К, 165 HZ\n– Клавиатура: ARDOR Gaming Kusarigama\n– Мышь: ARDOR Gaming ULTA\n– Наушники: Razer BlackShark V2"
    )
    bot.send_message(message.chat.id, reply, reply_markup=keyboard)


# Обработчик списка игр
@bot.message_handler(func=lambda m: m.text == "Игры")
def games_list(message):
    reply = (
        "Ea play & Steam\n"
        "— CS2\n—  Dota 2\n— Dead by Daylight\n— RUST\n— PUBG\n— Hunt showdown 1896 и др . . .\n\n"
        "BattleNet\n— World of Warcraft\n— Heartstone\n— StarCraft II\n— COD MW\n— Heroes of the Storm\n\n"
        "Epic Games\n— Fortnite\n— Genshin Impact\n— Valorant\n\n"
        "Внимание!\n"
        "Рекомендуем уточнить наличие других игр у  администратора клуба по рабочему номеру во вкладке «О клубе»"
    )

    bot.send_message(message.chat.id, reply, reply_markup=keyboard)


# Обработчик выбора магазина приложений
@bot.message_handler(func=lambda m: m.text == "LanGame")
def lan_game(message):
    reply = "Выберите магазин приложений:"
    bot.send_message(message.chat.id, reply, reply_markup=app_store_keyboard)


# Обработчик выбора магазина приложений
@bot.message_handler(func=lambda m: m.text in ["App Store", "Google Play"])
def app_store(message):
    if message.text == "App Store":
        reply = (
            "Ссылка на приложение в App Store:\n"
            "https://apps.apple.com/ru/app/langame/id1642484175\n"
            "Чтобы зарегистрировать клубный аккаунт:\n\n"
            "– Пройдите регистрацию в LanGame\n\n"
            "– Далее нажмите на иконку лупы, выберите клуб по адресу Проспект красного знамени 37(Godji Cyber Lounge)\n\n"
            "– Выбрав клуб нажмите на кнопку 'Забронировать'\n\n"
            "– Выберите дату и время бронирования\n\n"
            "– Выберите комнату и компьютер который вы хотите забронировать\n\n"
            "– Если вы бронируете несколько компьютеров, помните что для этого нужно чтобы у всех персон были зарегистрированны аккаунты в LanGame\n\n"
            "– Выберите тариф(Описание всех тарифов смотрите в вкладке (Тарифы)\n\n"
            "– Пополните баланс приложения\n\n"
            "– Готово, ждем вас в нашем клубе:)"
        )
    elif message.text == "Google Play":
        reply = (
            "Ссылка на приложение в Google Play:\n"
            "https://play.google.com/store/apps/details?id=com.f5computers.langame_aggregator&pcampaignid=web_share\n"
            "Чтобы зарегистрировать клубный аккаунт:\n\n"
            "– Пройдите регистрацию в LanGame\n\n"
            "– Далее нажмите на иконку лупы, выберите клуб по адресу Проспект красного знамени 37(Godji Cyber Lounge)\n\n"
            "– Выбрав клуб нажмите на кнопку 'Забронировать'\n\n"
            "– Выберите дату и время бронирования\n\n"
            "– Выберите комнату и компьютер который вы хотите забронировать\n\n"
            "– Если вы бронируете несколько компьютеров, помните что для этого нужно чтобы у всех персон были зарегистрированны аккаунты в LanGame\n\n"
            "– Выберите тариф(Описание всех тарифов смотрите в вкладке (Тарифы)\n\n"
            "– Пополните баланс приложения\n\n"
            "– Готово, ждем вас в нашем клубе:)"
        )
    bot.send_message(message.chat.id, reply, reply_markup=keyboard)


# Описание Тарифа
@bot.message_handler(func=lambda m: m.text == "Описание тарифов")
def games_list(message):
    reply = (
        "– Базовый(Время которое вы выбираете по своему желанию от 10 минут)\n\n"
        "– Пакет 3 часа(Выбрать его можно в диапозоне времени с 08:00 до 19:00)\n\n"
        "– Пакет 5 часов(Выбрать его можно в диапозоне времени с 08:00 до 17:00)\n\n"
        "– Пакет ночь активируется с 22:00 и действуйт до 8 утра\n(Внимание! При выходе из сессии после оплаты пакета ночь, деньги не возвращаются и сессия сгорает)\n\n"
        "– Пакет 'Геймер' можно активировать в любое время суток на 10 часов\n(Внимание! При выходе из сессии после оплаты пакета геймер, деньги не возвращаются и сессия сгорает)\n\n"
    )
    bot.send_message(message.chat.id, reply, reply_markup=keyboard)


# Акции
@bot.message_handler(func=lambda m: m.text == "Акции")
def games_list(message):
    reply = (
        "Бонусная программа\n"
        "– 200 бонусов за отзыв в 2Гис;\n\n"
        "– 100 бонусов за отзыв в LanGame\n\n"
        "– 100 бонусов за полную регистрацию\n\n"
        "Ссылка на 2Гис https://go.2gis.com/2vAk1"
    )
    bot.send_message(message.chat.id, reply, reply_markup=keyboard)


# Обработчик цен
@bot.message_handler(func=lambda m: m.text == "Цены")
def prices(message):
    image_url_vip = "https://radikal.cloud/i/2025-08-31-13.35.41.ejK6yB"
    image_url_duotrio = "https://radikal.cloud/i/2025-08-31-13.35.32.ej43fe"
    bot.send_photo(message.chat.id, photo=image_url_vip, reply_markup=keyboard)
    bot.send_photo(message.chat.id, photo=image_url_duotrio, reply_markup=keyboard)


@bot.message_handler(func=lambda m: m.text == "О клубе")
def games_list(message):
    reply = (
        "Мы компьютерный клуб в городе Владивосток по адресу проспект Красного Знамени 37, к нам можно добраться обойдя здание со стороны двора, черная дверь.\n\n"
        "– В нашем клубе есть возможность заказать кальян\n\n"
        "– Если возникнут трудности, вы всегда можете позвонить нам по рабочему телефону:\n"
        "+79341007799\n\n"
        "– Либо же написать нам в наш телеграм\n"
        "https://t.me/godji_social\n\n"
        "– Так же у нас есть собственный телеграм канал\n"
        "https://t.me/godji_vdk"
    )
    bot.send_message(message.chat.id, reply, reply_markup=keyboard)


# Основной цикл запуска бота
if __name__ == "__main__":
    print("Запускаю бота...")
    bot.polling(non_stop=True)
