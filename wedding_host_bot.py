import logging
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Настройка логирования
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# КОНФИГУРАЦИЯ - ЗАМЕНИТЕ НА СВОИ ДАННЫЕ
BOT_TOKEN = "8527722640:AAF6yPCw90XlagHT31SxDarBWf2EOVQ2j7o"
CHANNEL_ID = "@vedumoskva"  # Замените на username вашего канала (например '@wedding_channel')

# Контент для выдачи (примеры для ведущей)
BONUSES = {
    'checklist': {
        'name': 'Чек-лист подготовки к свадьбе',
        'file': 'checklist.pdf',
        'description': 'Полный чек-лист подготовки к свадьбе за 6 месяцев'
    },
    'script': {
        'name': 'Сценарий выкупа невесты',
        'file': 'script.pdf',
        'description': 'Авторский сценарий выкупа с конкурсами'
    },
    'music': {
        'name': 'Плейлист для банкета',
        'file': 'playlist.txt',
        'description': 'Подборка музыки для разных этапов свадьбы'
    },
    'tips': {
        'name': 'Советы по организации',
        'file': None,
        'description': '10 важных советов по организации мероприятия',
        'text': """
10 важных советов по организации свадьбы:

1. Начните планирование за 6-12 месяцев
2. Определите бюджет и придерживайтесь его
3. Составьте список гостей заранее
4. Забронируйте площадку и подрядчиков за 3-6 месяцев
5. Проведите репетицию за неделю до события
6. Подготовьте план B на случай непогоды
7. Назначьте координатора на день свадьбы
8. Создайте таймлайн мероприятия
9. Подготовьте emergency-kit (булавки, пятновыводитель и т.д.)
10. Наслаждайтесь процессом - это ваш день!

Для бронирования свяжитесь со мной!
"""
    }
}

# Проверка подписки на канал
async def check_subscription(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        return member.status in ['member', 'administrator', 'creator']
    except Exception as e:
        logger.error(f"Ошибка проверки подписки: {e}")
        return False

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name

    keyboard = [
        [InlineKeyboardButton("Получить бонусы", callback_data='get_bonuses')],
        [InlineKeyboardButton("Подписаться на канал", url=f'https://t.me/{CHANNEL_ID.replace("@", "")}')],
        [InlineKeyboardButton("О ведущей", callback_data='about')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    welcome_text = f"""Привет, {user_name}!

Я бот ведущей свадеб и праздников.

Здесь вы получите:
• Полезные чек-листы и материалы
• Сценарии для мероприятий
• Советы по организации
• Эксклюзивные бонусы

Подпишитесь на канал и получите доступ к бесплатным материалам!"""

    await update.message.reply_text(welcome_text, reply_markup=reply_markup)

# Обработка нажатий на кнопки
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
           if is_subscribed:
            keyboard = [
                [InlineKeyboardButton("💬 Речи для родителей", callback_data='speeches')],
                [InlineKeyboardButton("⬅️ Назад", callback_data='back_to_main')]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await query.edit_message_text(
                "Выберите бонус, который хотите получить:",
                reply_markup=reply_markup
            )

    [InlineKeyboardButton("💬 Речи для родителей", callback_data='speeches')],
    [InlineKeyboardButton("⬅️ Назад", callback_data='back')]
]

            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await query.edit_message_text(
                "Выберите бонус, который хотите получить:",
                reply_markup=reply_markup
            )
        else:
            keyboard = [
                [InlineKeyboardButton("Подписаться на канал", url=f'https://t.me/{CHANNEL_ID.replace("@", "")}')],
                [InlineKeyboardButton("Я подписался", callback_data='check_subscription')],
                [InlineKeyboardButton("Назад", callback_data='back_to_main')]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await query.edit_message_text(
                "Для получения бонусов необходимо подписаться на канал!\n\nПосле подписки нажмите 'Я подписался'",
                reply_markup=reply_markup
            )

    elif query.data == 'check_subscription':
        is_subscribed = await check_subscription(update, context)

        if is_subscribed:
            keyboard = [[InlineKeyboardButton("Получить бонусы", callback_data='get_bonuses')]]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await query.edit_message_text(
                "Отлично! Подписка подтверждена!\n\nТеперь вы можете получить все бонусы",
                reply_markup=reply_markup
            )
        else:
            keyboard = [
                [InlineKeyboardButton("Подписаться на канал", url=f'https://t.me/{CHANNEL_ID.replace("@", "")}')],
                [InlineKeyboardButton("Проверить снова", callback_data='check_subscription')]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)

            await query.edit_message_text(
                "Подписка не найдена.\n\nПожалуйста, подпишитесь на канал и нажмите 'Проверить снова'",
                reply_markup=reply_markup
            )

    elif query.data.startswith('bonus_'):
        bonus_key = query.data.replace('bonus_', '')
        bonus = BONUSES.get(bonus_key)
    elif query.data == 'speeches':
        keyboard = [[InlineKeyboardButton("⬅️ Назад", callback_data='get_bonuses')]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "💬 Речи для родителей:\n\n"
            "📥 Скачать файл: https://ваша-ссылка-на-файл.pdf\n\n"
            "Или загрузите файл в код и используйте send_document",
            reply_markup=reply_markup
        )

        if bonus:
            keyboard = [[InlineKeyboardButton("К списку бонусов", callback_data='get_bonuses')]]
            reply_markup = InlineKeyboardMarkup(keyboard)

            if bonus.get('text'):
                await query.edit_message_text(bonus['text'], reply_markup=reply_markup)
            elif bonus.get('file'):
                try:
                    # Попытка отправить файл
                    await context.bot.send_document(
                        chat_id=query.message.chat_id,
                        document=open(bonus['file'], 'rb'),
                        caption=bonus['description']
                    )
                    await query.edit_message_text(
                        f"{bonus['description']}\n\nФайл отправлен!",
                        reply_markup=reply_markup
                    )
                except Exception as e:
                    # Если файла нет
                    await query.edit_message_text(
                        f"{bonus['description']}\n\nДемо-режим: файл не найден.\nДобавьте файл '{bonus['file']}' в папку с ботом для отправки.",
                        reply_markup=reply_markup
                    )

    elif query.data == 'about':
        keyboard = [[InlineKeyboardButton("Назад", callback_data='back_to_main')]]
        reply_markup = InlineKeyboardMarkup(keyboard)

        about_text = """О ведущей

Профессиональная ведущая свадеб и праздников
Опыт работы: более 5 лет
Проведено мероприятий: 100+

Что я предлагаю:
• Индивидуальный подход к каждому событию
• Авторские сценарии
• Современная музыка и оборудование
• Полное сопровождение мероприятия

Контакты для бронирования:
Телефон: +7 (XXX) XXX-XX-XX
Instagram: @your_instagram"""

        await query.edit_message_text(about_text, reply_markup=reply_markup)

    elif query.data == 'back_to_main':
        keyboard = [
            [InlineKeyboardButton("Получить бонусы", callback_data='get_bonuses')],
            [InlineKeyboardButton("Подписаться на канал", url=f'https://t.me/{CHANNEL_ID.replace("@", "")}')],
            [InlineKeyboardButton("О ведущей", callback_data='about')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(
            "Главное меню\n\nВыберите действие:",
            reply_markup=reply_markup
        )

# Команда помощи
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = """Помощь по использованию бота

Доступные команды:
/start - Начать работу с ботом
/help - Показать это сообщение

Как получить бонусы:
1. Подпишитесь на канал
2. Нажмите "Получить бонусы"
3. Выберите интересующий материал

Возникли проблемы? Напишите @ваш_username"""

    await update.message.reply_text(help_text)

# Главная функция
async def main():
    # Создание приложения
    application = Application.builder().token(BOT_TOKEN).build()

    # Регистрация обработчиков
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_handler))

    # Запуск бота
    logger.info("Бот запущен!")
    await application.initialize()
    await application.start()
    await application.updater.start_polling()

    # Бесконечный цикл для поддержания работы
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        logger.info("Остановка бота...")
        await application.stop()

if __name__ == '__main__':
    # Исправление для Python 3.14
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
