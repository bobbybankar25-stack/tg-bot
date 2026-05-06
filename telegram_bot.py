#!/usr/bin/env python3
# ============================================================
#   TELEGRAM BOT — Full Working Code
#   Install karo: pip install python-telegram-bot requests
#   Run karo: python telegram_bot.py
# ============================================================

import logging
import urllib.parse
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes, ConversationHandler
)

# ─── CONFIG ────────────────────────────────────────────────
BOT_TOKEN = "8004293556:AAFbaMWD9v5oOE45nIIHNDCBjBo0PTC8uEw"
ADMIN_ID  = 7872257575   # Bobby ka Telegram ID — yahan bookings ayengi
# ───────────────────────────────────────────────────────────

logging.basicConfig(level=logging.INFO)

# ─── STATES ────────────────────────────────────────────────
(
    MAIN_MENU,
    VIDEO_PACKAGE,
    AGE_CONFIRM,
    SELECT_STATE,
    ENTER_CITY,
    ENTER_HOTEL,
    SELECT_PLAN,
    ENTER_NAME,
    ENTER_PHONE,
) = range(9)

# ─── ALL INDIA STATES + UTs ─────────────────────────────────
STATES = [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar",
    "Chhattisgarh", "Goa", "Gujarat", "Haryana", "Himachal Pradesh",
    "Jharkhand", "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra",
    "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab",
    "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
    "Uttar Pradesh", "Uttarakhand", "West Bengal",
    "Delhi", "Jammu & Kashmir", "Ladakh", "Chandigarh",
    "Puducherry", "Andaman & Nicobar", "Dadra & NH", "Lakshadweep"
]

# ─── HELPER: State buttons (4 per row) ─────────────────────
def state_keyboard():
    buttons = []
    row = []
    for i, state in enumerate(STATES):
        row.append(InlineKeyboardButton(state, callback_data=f"state_{state}"))
        if len(row) == 2:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)
    buttons.append([InlineKeyboardButton("🔙 Wapas Jao", callback_data="back_main")])
    return InlineKeyboardMarkup(buttons)

# ─── /start ────────────────────────────────────────────────
async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data.clear()
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("📹 Nude Video Call", callback_data="video_call")],
        [InlineKeyboardButton("🏠 Sexx Service", callback_data="personal_service")],
    ])
    await update.effective_message.reply_text(
        "💦 *Namaste Dost!*\n\n"
        "All India Sex Service! 😊\n"
        "Aap kya chahte hain? Niche se chuniye 👇",
        parse_mode="Markdown",
        reply_markup=keyboard
    )
    return MAIN_MENU

# ─── MAIN MENU HANDLER ─────────────────────────────────────
async def main_menu(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "video_call":
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("📦 20 Min Nude Call — ₹100", callback_data="pkg_20")],
            [InlineKeyboardButton("📦 30 Min Nude Call — ₹150", callback_data="pkg_30")],
            [InlineKeyboardButton("🔙 Wapas Jao", callback_data="back_main")],
        ])
        await query.edit_message_text(
            "📹 *Video Call*\n\n"
            "Apna package chuniye 👇",
            parse_mode="Markdown",
            reply_markup=keyboard
        )
        return VIDEO_PACKAGE

    elif query.data == "personal_service":
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Haan, main 18+ hun", callback_data="age_yes")],
            [InlineKeyboardButton("❌ Nahi", callback_data="age_no")],
        ])
        await query.edit_message_text(
            "⚠️ *Age Confirmation*\n\n"
            "Kya aap 18 saal ya usse bade hain?\n\n"
            "Yeh service sirf adults ke liye hai 🙏",
            parse_mode="Markdown",
            reply_markup=keyboard
        )
        return AGE_CONFIRM

# ─── VIDEO PACKAGE ─────────────────────────────────────────
async def video_package(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "back_main":
        return await start(update, ctx)

    pkg = "20 Min Call — ₹100" if query.data == "pkg_20" else "30 Min Call — ₹150"
    ctx.user_data["video_pkg"] = pkg

    # Notify admin
    user = update.effective_user
    admin_msg = (
        f"🔔 *Naya Video Call Request!*\n\n"
        f"👤 User: {user.full_name}\n"
        f"🆔 Telegram: @{user.username or 'N/A'} ({user.id})\n"
        f"📦 Package: {pkg}"
    )
    try:
        await ctx.bot.send_message(ADMIN_ID, admin_msg, parse_mode="Markdown")
    except Exception:
        pass

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🏠 Main Menu", callback_data="go_home")],
    ])
    await query.edit_message_text(
        f"✅ *Done! Request Mil Gayi!*\n\n"
        f"📦 Package: *{pkg}*\n\n"
        f"Jaldi hi aapse contact kiya jayega! 🙏\n"
        f"Koi bhi problem ho to @darshan_20011 pe message karo 😊",
        parse_mode="Markdown",
        reply_markup=keyboard
    )
    return MAIN_MENU

# ─── AGE CONFIRM ───────────────────────────────────────────
async def age_confirm(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "age_no":
        await query.edit_message_text(
            "😔 *Sorry Dost!*\n\n"
            "Yeh service 18+ ke liye hai.\n"
            "Aap /start karke dobara try kar sakte ho 🙏"
        )
        return ConversationHandler.END

    # Show states
    await query.edit_message_text(
        "📍 *💦Sex Ke Liye Apna State Chuniye* 👇\n\n"
        "Jo state mein aap hain woh select karo:",
        parse_mode="Markdown",
        reply_markup=state_keyboard()
    )
    return SELECT_STATE

# ─── SELECT STATE ──────────────────────────────────────────
async def select_state(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "back_main":
        return await start(update, ctx)

    state = query.data.replace("state_", "")
    ctx.user_data["state"] = state

    await query.edit_message_text(
        f"📍 State: *{state}*\n\n"
        f"Ab apne *Sheher ka naam* likho 👇\n\n"
        f"_(Jaise: Indore, Nagpur, Raipur)_",
        parse_mode="Markdown"
    )
    return ENTER_CITY

# ─── ENTER CITY ────────────────────────────────────────────
async def enter_city(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    city = update.message.text.strip()
    ctx.user_data["city"] = city

    # Google Maps OYO search link
    query_text = f"OYO hotels near {city} {ctx.user_data.get('state', '')}"
    encoded = urllib.parse.quote(query_text)
    maps_url = f"https://www.google.com/maps/search/{encoded}"
    oyo_url  = f"https://www.oyorooms.com/search/?location={urllib.parse.quote(city)}"

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🗺️ Google Maps Pe Sex Ke Liye Hotels Dekho", url=maps_url)],
        [InlineKeyboardButton("🏨 OYO Pe Hotels Dekho Sex Ke Liye", url=oyo_url)],
        [InlineKeyboardButton("✅ Hotel Dekh Liya — Aage Badho", callback_data="hotel_seen")],
    ])
    await update.message.reply_text(
        f"🔍 *{city}* ke aas paas hotels dhundh rahe hain...\n\n"
        f"Niche buttons dabao aur hotel dekho 👇\n"
        f"Pasand aaya to *'Aage Badho'* dabao!",
        parse_mode="Markdown",
        reply_markup=keyboard
    )
    return ENTER_HOTEL

# ─── HOTEL SEEN → ENTER HOTEL NAME ────────────────────────
async def hotel_seen(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    await query.edit_message_text(
        "🏨 *Hotel Ka Naam Likho* 👇\n\n"
        "Jo hotel aapne pasand kiya uska naam type karo:",
        parse_mode="Markdown"
    )
    return ENTER_HOTEL

async def enter_hotel(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    # This handles text input for hotel name
    if update.message:
        hotel = update.message.text.strip()
        ctx.user_data["hotel"] = hotel

        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("🔴 1 Girl — ₹4,000 + Room Charges", callback_data="plan_1")],
            [InlineKeyboardButton("🟡 2 Girls — ₹8,000 + Room Charges", callback_data="plan_2")],
            [InlineKeyboardButton("🟢 3 Girls — ₹15,000 + Room Charges", callback_data="plan_3")],
        ])
        await update.message.reply_text(
            f"✅ Hotel: *{hotel}*\n\n"
            f"Ab apna *Plan* chuniye 👇",
            parse_mode="Markdown",
            reply_markup=keyboard
        )
        return SELECT_PLAN

# ─── SELECT PLAN ───────────────────────────────────────────
async def select_plan(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    plans = {
        "plan_1": "🔴 1 Girl — ₹4,000 + Room Charges",
        "plan_2": "🟡 2 Girls — ₹8,000 + Room Charges",
        "plan_3": "🟢 3 Girls — ₹15,000 + Room Charges",
    }
    ctx.user_data["plan"] = plans[query.data]

    await query.edit_message_text(
        f"✅ Plan: *{plans[query.data]}*\n\n"
        f"Ab apna *Naam* likho 👇",
        parse_mode="Markdown"
    )
    return ENTER_NAME

# ─── ENTER NAME ────────────────────────────────────────────
async def enter_name(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data["name"] = update.message.text.strip()
    await update.message.reply_text(
        f"👤 Naam: *{ctx.user_data['name']}*\n\n"
        f"Ab apna *Phone Number* likho 👇\n"
        f"_(Jaise: 9876543210)_",
        parse_mode="Markdown"
    )
    return ENTER_PHONE

# ─── ENTER PHONE ───────────────────────────────────────────
async def enter_phone(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    phone = update.message.text.strip()
    ctx.user_data["phone"] = phone

    d = ctx.user_data
    user = update.effective_user

    # Send to admin
    admin_msg = (
        f"🔔 *Naya Personal Service Request!*\n\n"
        f"👤 Naam: {d.get('name')}\n"
        f"📱 Phone: {d.get('phone')}\n"
        f"🆔 Telegram: @{user.username or 'N/A'} ({user.id})\n"
        f"📍 State: {d.get('state')}\n"
        f"🏘️ Sheher/Gaon: {d.get('city')}\n"
        f"🏨 Hotel: {d.get('hotel')}\n"
        f"📦 Plan: {d.get('plan')}"
    )
    try:
        await ctx.bot.send_message(ADMIN_ID, admin_msg, parse_mode="Markdown")
    except Exception:
        pass

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🏠 Main Menu", callback_data="go_home")],
    ])
    await update.message.reply_text(
        f"✅ *Shukriya {d.get('name')} ji!*\n\n"
        f"Aapki request hame mil gayi hai 🙏\n\n"
        f"📦 Plan: *{d.get('plan')}*\n"
        f"🏨 Hotel: *{d.get('hotel')}*\n"
        f"📍 Location: *{d.get('city')}, {d.get('state')}*\n\n"
        f"Jaldi hi aapse contact kiya jayega! 😊\n"
        f"Koi sawaal ho to @darshan_20011 pe message karo",
        parse_mode="Markdown",
        reply_markup=keyboard
    )
    return ConversationHandler.END

# ─── GO HOME ───────────────────────────────────────────────
async def go_home(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await start(update, ctx)
    return MAIN_MENU

# ─── FALLBACK ──────────────────────────────────────────────
async def fallback(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "😊 Koi baat nahi!\n"
        "/start likhke dobara shuru karo 👇"
    )
    return ConversationHandler.END

# ─── MAIN ──────────────────────────────────────────────────
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            MAIN_MENU: [
                CallbackQueryHandler(main_menu, pattern="^(video_call|personal_service)$"),
                CallbackQueryHandler(go_home, pattern="^go_home$"),
            ],
            VIDEO_PACKAGE: [
                CallbackQueryHandler(video_package, pattern="^(pkg_20|pkg_30|back_main)$"),
            ],
            AGE_CONFIRM: [
                CallbackQueryHandler(age_confirm, pattern="^(age_yes|age_no)$"),
            ],
            SELECT_STATE: [
                CallbackQueryHandler(select_state, pattern="^(state_|back_main)"),
            ],
            ENTER_CITY: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, enter_city),
            ],
            ENTER_HOTEL: [
                CallbackQueryHandler(hotel_seen, pattern="^hotel_seen$"),
                MessageHandler(filters.TEXT & ~filters.COMMAND, enter_hotel),
            ],
            SELECT_PLAN: [
                CallbackQueryHandler(select_plan, pattern="^plan_"),
            ],
            ENTER_NAME: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, enter_name),
            ],
            ENTER_PHONE: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, enter_phone),
            ],
        },
        fallbacks=[
            CommandHandler("start", start),
            MessageHandler(filters.TEXT, fallback),
        ],
    )

    app.add_handler(conv)
    print("✅ Bot chal raha hai... (Ctrl+C se band karo)")
    app.run_polling()

if __name__ == "__main__":
    main()
