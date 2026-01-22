import telebot
from telebot import types

# --- НАЛАШТУВАННЯ ---
TOKEN = "8230462988:AAG6dQvJojwU0EOzGKKG0t26rOeXQ4bVd4s"
bot = telebot.TeleBot(TOKEN)

# Словник для збереження стану (який шаблон обрав користувач)
user_states = {}

# --- ПРЕМІУМ ЕМОДЗІ ---
TRIDENT_EMOJI_ID = "5316838855800793553"  # Для Шаблону 1
ROCKET_EMOJI_ID = ""  # Для Шаблонів 2, 3, 4
LIGHT_EMOJI_ID = ""

# --- БАЗИ ДАНИХ НАЗВ ---

# База для Шаблонів 1 та 3
NAMES_STANDARD = {
    'Київ': 'Київ і обл',
    'Харків': 'Харків і обл',
    'Одеса': 'Одеса і обл',
    'Львів': 'Львів і обл',
    'Дніпро': 'Дніпро і обл',
    'Запоріжжя': 'Запоріжжя',
    'Миколаїв': 'Миколаїв і обл',
    'Івано-Франківськ': 'Франківськ',
    'Кривий Ріг': 'Кривий Ріг',
    'Рівне': 'Рівне і обл',
    'Чернівці': 'Чернівці і обл',
    'Черкаси': 'Черкаси і обл',
    'Суми': 'Суми і обл',
    'Житомир': 'Житомир і обл',
    'Кропивницький': 'Кропивницький',
    'Тернопіль': 'Тернопіль і обл',
    'Луцьк': 'Луцьк і обл',
    'Хмельницкий': 'Хмельницький',
    'Полтава': 'Полтава і обл',
    'Ужгород': 'Ужгород і обл',
    'Чернігів': 'Чернігів і обл',
    'Вінниця': 'Вінниця і обл',
    'Херсон': 'Херсон і обл',
    'Кременчук': 'Кременчук'
}

# База для Шаблону 4
NAMES_ADJECTIVE = {
    'Київ': 'Київська',
    'Харків': 'Харківська',
    'Львів': 'Львівська',
    'Вінниця': 'Вінницька',
    'Дніпро': 'Дніпропетровська',
    'Запоріжжя': 'Запорізька',
    'Івано-Франківськ': 'Івано-Франківська',
    'Рівне': 'Рівненська',
    'Хмельницкий': 'Хмельницька',
    'Одеса': 'Одеська',
    'Чернігів': 'Чернігівська',
    'Тернопіль': 'Тернопільська',
    'Чернівці': 'Чернівецька',
    'Житомир': 'Житомирська',
    'Кривий Ріг': 'Криворізька',
    'Черкаси': 'Черкаська',
    'Полтава': 'Полтавська',
    'Суми': 'Сумська',
    'Кропивницький': 'Кіровоградська',
    'Луцьк': 'Волинська',
    'Ужгород': 'Закарпатська'
}

# Для Шаблону 2
NAMES_CITIES = {
    'Київ': 'Київ',
    'Харків': 'Харків',
    'Львів': 'Львів',
    'Вінниця': 'Вінниця',
    'Дніпро': 'Дніпро',
    'Запоріжжя': 'Запоріжжя',
    'Івано-Франківськ': 'Івано-Франківськ',
    'Рівне': 'Рівне',
    'Хмельницкий': 'Хмельницький',
    'Одеса': 'Одеса',
    'Чернігів': 'Чернігів',
    'Тернопіль': 'Тернопіль',
    'Чернівці': 'Чернівці',
    'Житомир': 'Житомир',
    'Кривий Ріг': 'Кривий Ріг',
    'Черкаси': 'Черкаси',
    'Полтава': 'Полтава',
    'Суми': 'Суми',
    'Кропивницький': 'Кропивницький',
    'Луцьк': 'Луцьк',
    'Ужгород': 'Ужгород'
}


# --- ДОПОМІЖНІ ФУНКЦІЇ ---

def get_emoji_tag(emoji_id, default_emoji):
    """Формує тег для преміум емодзі або повертає звичайне"""
    if emoji_id:
        return f'<tg-emoji emoji-id="{emoji_id}">{default_emoji}</tg-emoji>'
    return default_emoji


def main_menu_keyboard():
    """Створює головне меню кнопок"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    buttons = [
        types.KeyboardButton('🔱 Шаблон 1: Київ і обл - [підключити]'),
        types.KeyboardButton('🚀 Шаблон 2: Київ та область → [Стан небезпеки]'),
        types.KeyboardButton('🚀 Шаблон 3: Київ і обл - [підключити]'),
        types.KeyboardButton('🚀 Шаблон 4: Київська — ПІДКЛЮЧИТИ'),
        types.KeyboardButton('🔗 Шаблон 5: Текст (Гіперпосилання)'),
        types.KeyboardButton('⚡️ Шаблон 6: Київ та область'),
        types.KeyboardButton('Вихід ❌')
    ]
    markup.add(*buttons)
    return markup


# --- ОБРОБНИКИ КОМАНД ТА ШПИГУНІВ ---

@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    user_states[chat_id] = None
    welcome_text = (
        "<b>Бот-форматувальник запущено!</b>\n\n"
        "1. Оберіть шаблон у меню нижче.\n"
        "2. Надішліть дані.\n"
        "3. Отримайте готовий результат.\n\n"
    )
    bot.send_message(chat_id, welcome_text, reply_markup=main_menu_keyboard(), parse_mode='HTML')


# --- ОСНОВНА ОБРОБКА ТЕКСТУ ---

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    chat_id = message.chat.id
    text = message.text

    # Обробка системних кнопок
    if text == 'Вихід ❌':
        user_states[chat_id] = None
        bot.send_message(chat_id, "Бот вимкнено. Для старту тисніть /start",
                         reply_markup=types.ReplyKeyboardRemove())
        return

    if text in [
        '🔱 Шаблон 1: Київ і обл - [підключити]',
        '🚀 Шаблон 2: Київ та область → [Стан небезпеки]',
        '🚀 Шаблон 3: Київ і обл - [підключити]',
        '🚀 Шаблон 4: Київська — ПІДКЛЮЧИТИ',
        '🔗 Шаблон 5: Текст (Гіперпосилання)',
        '⚡️ Шаблон 6: Київ та область'
    ]:

        user_states[chat_id] = text
        bot.send_message(chat_id,
                         f"✅ <b>Обрано {text}</b>\n",
                         parse_mode='HTML')
        return

    current_template = user_states.get(chat_id)
    if not current_template:
        bot.send_message(chat_id, "⚠️ Будь ласка, спочатку оберіть шаблон у меню нижче.")
        return

    # --- ЛОГІКА ПАРСИНГУ ---
    try:
        normalized_text = text.replace('\n', '|')
        raw_parts = normalized_text.split('|')

        user_data = {}
        kyiv_link = ""

        for part in raw_parts:
            if ' - ' in part:
                city, link = part.split(' - ', 1)
                city_name = city.strip()
                link_url = link.strip()

                user_data[city_name] = link_url

                # Для "Інших областей"
                if city_name == 'Київ':
                    kyiv_link = link_url

        if not user_data:
            bot.send_message(chat_id,"❌ Не вдалося розпізнати дані", parse_mode='HTML')
            return

        # --- ФОРМУВАННЯ РЕЗУЛЬТАТУ ---
        result_text = ""

        # Шаблон 1: 🔱 Назва - [підключити]
        if current_template == '🔱 Шаблон 1: Київ і обл - [підключити]':
            #emoji = get_emoji_tag(TRIDENT_EMOJI_ID, "🔱")
            emoji = f'<tg-emoji emoji-id="{TRIDENT_EMOJI_ID}">🔱</tg-emoji>'
            for city, link in user_data.items():
                display_name = NAMES_STANDARD.get(city, city)
                result_text += f"{emoji} {display_name} - <a href='{link}'>[підключити]</a>\n"

        # Шаблон 2: 🚀 Місто та область → [Стан небезпеки]
        elif current_template == '🚀 Шаблон 2: Київ та область → [Стан небезпеки]':
            emoji = get_emoji_tag(ROCKET_EMOJI_ID, "🚀")
            for city, link in user_data.items():
                display_name = NAMES_CITIES.get(city, city)
                result_text += f"{emoji} {display_name} та область → <a href='{link}'>[Стан небезпеки]</a>\n"

        # Шаблон 3: 🚀 Назва - [підключити] + ІНША ОБЛАСТЬ
        elif current_template == '🚀 Шаблон 3: Київ і обл - [підключити]':
            emoji = get_emoji_tag(ROCKET_EMOJI_ID, "🚀")
            for city, link in user_data.items():
                display_name = NAMES_STANDARD.get(city, city)
                result_text += f"{emoji} {display_name} - <a href='{link}'>[підключити]</a>\n"
            if kyiv_link:
                result_text += f"{emoji} ІНША ОБЛАСТЬ - <a href='{kyiv_link}'>[підключити]</a>\n"

        # Шаблон 4: 🚀 Прикметник — ПІДКЛЮЧИТИ + ІНШИЙ РЕГІОН
        elif current_template == '🚀 Шаблон 4: Київська — ПІДКЛЮЧИТИ':
            emoji = get_emoji_tag(ROCKET_EMOJI_ID, "🚀")
            for city, link in user_data.items():
                display_name = NAMES_ADJECTIVE.get(city, city)
                result_text += f"{emoji} {display_name} — <a href='{link}'>ПІДКЛЮЧИТИ</a>\n"
            if kyiv_link:
                result_text += f"{emoji} ІНШИЙ РЕГІОН — <a href='{kyiv_link}'>ПІДКЛЮЧИТИ</a>\n"

        elif current_template == '🔗 Шаблон 5: Текст (Гіперпосилання)':
            for city, link in user_data.items():
                result_text += f"<a href='{link}'>{city}</a>\n"

        elif current_template == '⚡️ Шаблон 6: Київ та область':
            emoji = get_emoji_tag(LIGHT_EMOJI_ID, "⚡️")
            for city, link in user_data.items():
                display_name = NAMES_CITIES.get(city, city)
                result_text += f"<a href='{link}'>{emoji} {display_name} та область</a>\n"

        if result_text:
            bot.send_message(chat_id, result_text, parse_mode='HTML', disable_web_page_preview=True)

    except Exception as e:
        bot.send_message(chat_id, f"🧨 Сталася помилка: {e}")


if __name__ == '__main__':
    print("Бот запущений...")
    # bot.polling(none_stop=True)
    try:
        bot.infinity_polling()
    except Exception as e:
        print("Critical error: ", e)