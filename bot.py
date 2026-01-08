import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# ════════════════════════════════════════════════════════════
# 🔑 ВСТАВЬТЕ СЮДА ВАШ ТОКЕН ОТ @BotFather:
TOKEN = "8530182905:AAFuI22_zZLldT_LdBxgi1CuKP-Gb09yu4Y"
# ════════════════════════════════════════════════════════════
# ЗАМЕНИТЕ текст выше на ваш настоящий токен!
# Токен выглядит примерно так: 6123456789:AAHdqTcvCH1vGWJ...

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    await update.message.reply_text(
        """🚨 НУЖНЫ ПРАВА? 🚨

Не хочешь тратить 6 месяцев на автошколу?
Надоели бесконечные пересдачи в ГИБДД?
Лишили прав и не хочешь ждать 1-2 года

✅ Решение есть: https://documentsru.github.io/PRAVA.RU/

Что получаешь:
• Права ЛЮБОЙ категории за 3-7 дней
• 100% внесение в базу ГИБДД
• Проверка через Госуслуги
• Официальные бланки Госзнака
• Поэтапная оплата — без рисков

📞  оставляй заявку на сайте:
https://documentsru.github.io/PRAVA.RU/ 
 \n"""
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help"""
    await update.message.reply_text(
        "📋 Доступные команды:\n"
        "/start - Начать диалог\n"
        "/help - Помощь"
    )

def main():
    """Запуск бота"""
    # Создаем приложение
    app = Application.builder().token(TOKEN).build()
    
    # Добавляем обработчики команд
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    
    # Запускаем бота
    print("✅ Бот запускается...")
    print(f"✅ Используется токен: {TOKEN[:10]}...")
    app.run_polling()

if __name__ == '__main__':
    main()