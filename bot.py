import os
import logging
import asyncio
from typing import Dict
from datetime import datetime

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.constants import ParseMode

# ТОКЕН
TOKEN = "8562359492:AAFWc3XXKAtCkCh_Y8uznLcY6lFZFdI7gn0"

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# СПИСОК ОФФЕРОВ (кнопки и ссылки)
OFFERS = [
    {
        "name": "🔒 Лучший VPN (обходит глушилки)",
        "url": "https://t.me/ruvpn?start=partner_1860340689",
        "description": "Самый надежный VPN, работает даже при блокировках"
    },
    {
        "name": "🌐 Яндекс Браузер (работает при глушении связи)",
        "url": "https://vk.cc/cVUvvJ",
        "description": "Браузер с защищенным режимом"
    },
    {
        "name": "📦 Яндекс Плюс (подписка за 1₽)",
        "url": "https://vk.cc/cVUMu5",
        "description": "🔑 ПРОМОКОД: 328652SPMA"
    },
    {
        "name": "🛒 Купер (доставка продуктов)",
        "url": "https://trk.ppdu.ru/click/fEk7af4X?erid=2SDnjd8jdBo",
        "description": "Скидка на первый заказ"
    },
    {
        "name": "🌏 AliExpress (AliExpress)",
        "url": "https://trk.ppdu.ru/click/OAcMpdcV?erid=2SDnjcM2X3K",
        "description": "Промокоды и скидки"
    },
    {
        "name": "🎬 Старт (видеосервис)",
        "url": "https://start.ru/code?promocode=poisk1&utm_source=yandex_search&utm_medium=cpc_perf&utm_campaign=promocode_poisk1_ru&utm_term=промокод%20старт&etext=2202.l3pJ5nQm2RazLnYSd5yMyEvlD_EkSaJA_ZsgmXOExZ2ZPT34vcjcszKAeLmVodwyZGJndW1waXRnZGNpZ3ppdQ.4e7a3cb16de5208b40c39d5ba0fbaca82eff6a5f&yclid=7680411502280966143&ybaip=1",
        "description": "🔑 ПРОМОКОД: exc2j9mr"
    },
    {
        "name": "💳 СберПрайм (подписка за 1₽)",
        "url": "https://vk.cc/cVUvEb",
        "description": "Скидки на такси, доставку и кино"
    },
    {
        "name": "🎬 24ТВ (видеосервис)",
        "url": "https://vk.cc/cVUwtW",
        "description": "Лучший видео сервис"
    },
    {
        "name": "☁️ Яндекс 360 (облако)",
        "url": "https://trk.ppdu.ru/click/jPMDcaQ4?erid=2SDnjdibHiV",
        "description": "🔑 ПРОМОКОД: excVTHM7P269S"
    },
    {
        "name": "🍕 Яндекс Еда (доставка)",
        "url": "https://go.cpaex.ru/click?o=3360&a=34645&link_id=10768",
        "description": "Скидка на первый заказ"
    },
    {
        "name": "⚡ Winline (ставки)",
        "url": "https://go.cpaex.ru/click?o=2754&a=34645",
        "description": "Бонус за регистрацию"
    }
]

def get_keyboard():
    """Создает клавиатуру со всеми офферами"""
    keyboard = []
    for i, offer in enumerate(OFFERS):
        # Добавляем кнопку с названием оффера
        keyboard.append([InlineKeyboardButton(offer["name"], callback_data=f"offer_{i}")])
    # Добавляем кнопку "Все ссылки"
    keyboard.append([InlineKeyboardButton("🔗 ПОКАЗАТЬ ВСЕ ССЫЛКИ", callback_data="show_all")])
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Приветственное сообщение и главное меню"""
    user = update.effective_user
    text = (
        f"🎁 ДОБРО ПОЖАЛОВАТЬ В БОТ С ТРИАЛ-ОФФЕРАМИ! 🎁\n\n"
        f"Привет, {user.first_name}! 👋\n\n"
        f"Здесь собраны лучшие предложения, скидки и промокоды:\n\n"
        f"✨ <b>Что ты найдешь:</b>\n"
        f"   • VPN для обхода блокировок\n"
        f"   • Подписки за 1 рубль\n"
        f"   • Промокоды на скидку\n"
        f"   • Бесплатные сервисы\n\n"
        f"👇 <b>Выбери интересующее предложение:</b>"
    )
    
    await update.message.reply_text(
        text=text,
        reply_markup=get_keyboard(),
        parse_mode=ParseMode.HTML
    )

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик нажатий на кнопки"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data == "show_all":
        # Показываем все ссылки сразу
        text = "🔗 <b>ВСЕ ССЫЛКИ И ПРОМОКОДЫ:</b>\n\n"
        for offer in OFFERS:
            text += f"• <b>{offer['name']}</b>\n"
            text += f"  🔗 {offer['url']}\n"
            if "ПРОМОКОД" in offer.get("description", ""):
                text += f"  🔑 {offer['description']}\n"
            text += "\n"
        text += "📝 <i>Нажми на ссылку, чтобы перейти</i>"
        
        await query.edit_message_text(
            text=text,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=True
        )
        return
    
    if data.startswith("offer_"):
        # Показываем конкретный оффер
        index = int(data.split("_")[1])
        offer = OFFERS[index]
        
        text = (
            f"🎁 <b>{offer['name']}</b>\n\n"
            f"📝 {offer['description']}\n\n"
            f"🔗 <b>ССЫЛКА:</b>\n"
            f"{offer['url']}\n\n"
            f"👇 <i>Нажми на ссылку выше, чтобы перейти</i>\n\n"
            f"◀️ Нажми «Назад», чтобы вернуться в меню"
        )
        
        keyboard = [[InlineKeyboardButton("◀️ НАЗАД В МЕНЮ", callback_data="back")]]
        await query.edit_message_text(
            text=text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=True
        )
        return
    
    elif data == "back":
        # Возвращаемся в главное меню
        user = update.effective_user
        text = (
            f"🎁 ДОБРО ПОЖАЛОВАТЬ В БОТ С ТРИАЛ-ОФФЕРАМИ! 🎁\n\n"
            f"Привет, {user.first_name}! 👋\n\n"
            f"Здесь собраны лучшие предложения, скидки и промокоды:\n\n"
            f"✨ <b>Что ты найдешь:</b>\n"
            f"   • VPN для обхода блокировок\n"
            f"   • Подписки за 1 рубль\n"
            f"   • Промокоды на скидку\n"
            f"   • Бесплатные сервисы\n\n"
            f"👇 <b>Выбери интересующее предложение:</b>"
        )
        await query.edit_message_text(
            text=text,
            reply_markup=get_keyboard(),
            parse_mode=ParseMode.HTML
        )
        return

def main():
    print("🚀 БОТ ЗАПУСКАЕТСЯ...")
    print("🎁 Trial Offer Bot")
    print(f"📋 Всего офферов: {len(OFFERS)}")
    print("   1. VPN (обход блокировок)")
    print("   2. Яндекс Браузер")
    print("   3. Яндекс Плюс (1₽)")
    print("   4. Купер")
    print("   5. AliExpress")
    print("   6. Старт (промокод exc2j9mr)")
    print("   7. СберПрайм (1₽)")
    print("   8. 24ТВ")
    print("   9. Яндекс 360 (промокод excVTHM7P269S)")
    print("   10. Яндекс Еда")
    print("   11. Winline")
    
    application = Application.builder().token(TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(handle_callback))
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()