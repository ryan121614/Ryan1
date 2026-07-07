import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Your Bot Token
TOKEN = "8921585071:AAHX1g9yqqsuDDJRNtusFyca7-pjJN0gpZ0"

# Owner's Telegram User ID
OWNER_ID = 5637721724

# --- Content Sections ---

MAIN_MENU_TEXT = """
🤖 *Ryan Official Diamond Store*

မင်္ဂလာပါ 👋 Ryan Official Diamond Store မှ ကြိုဆိုပါတယ်။

ကျေးဇူးပြု၍ အောက်ပါ Menu မှ ရွေးချယ်ပေးပါ။
"""

DIAMOND_PACKAGES = {
    "1": ("11 Diamonds", "1,000 Ks"),
    "2": ("22 Diamonds", "1,900 Ks"),
    "3": ("55 Diamonds", "3,400 Ks"),
    "4": ("86 Diamonds", "5,200 Ks"),
    "5": ("172 Diamonds", "10,400 Ks"),
    "6": ("257 Diamonds", "15,100 Ks"),
    "7": ("343 Diamonds", "20,300 Ks"),
    "8": ("429 Diamonds", "25,500 Ks"),
    "9": ("515 Diamonds", "30,700 Ks"),
    "10": ("600 Diamonds", "35,400 Ks"),
    "11": ("706 Diamonds", "40,800 Ks"),
    "12": ("878 Diamonds", "51,200 Ks"),
    "13": ("963 Diamonds", "55,900 Ks"),
    "14": ("1135 Diamonds", "66,300 Ks"),
    "15": ("1412 Diamonds", "81,600 Ks"),
    "16": ("1755 Diamonds", "101,900 Ks"),
    "17": ("2195 Diamonds", "123,500 Ks"),
    "18": ("2538 Diamonds", "143,800 Ks"),
    "19": ("2901 Diamonds", "164,300 Ks"),
    "20": ("3244 Diamonds", "184,600 Ks"),
    "21": ("3688 Diamonds", "206,000 Ks"),
    "22": ("4394 Diamonds", "246,800 Ks"),
    "23": ("4994 Diamonds", "282,200 Ks"),
    "24": ("5532 Diamonds", "311,100 Ks"),
    "25": ("Weekly Pass", "6,500 Ks"),
    "26": ("Twilight Pass", "34,200 Ks"),
    "27": ("50+50 Double", "3,300 Ks"),
    "28": ("150+150 Double", "10,000 Ks"),
    "29": ("250+250 Double", "16,000 Ks"),
    "30": ("500+500 Double", "32,700 Ks"),
}

def get_package_list_text():
    text = "📦 *Available Packages (နံပါတ်ရွေးပါ)*\n\n"
    for num, (name, price) in DIAMOND_PACKAGES.items():
        text += f"🔹 {num}. {name} — {price}\n"
    text += "\nဝယ်ယူလိုသော Package ၏ *နံပါတ်* ကို ပို့ပေးပါ။"
    return text

PAYMENT_INFO = """
5️⃣ *ငွေလွှဲအကောင့်*

💳 *Wave Money*
09 671893302
SanJay Kuu Mar

💳 *KBZPay*
09893696504
Mg Aye Chan Aung
"""

ADMIN_INFO = """
6️⃣ *Admin*

Telegram: @AK47No2

📌 လျော့ဈေးမရှိပါ။
📌 အကြွေးမရပါ။
"""

# --- Keyboard Setup ---

keyboard = [
    ["1️⃣ Diamond Price List", "2️⃣ Special Pass"],
    ["3️⃣ Double Diamond", "4️⃣ Order တင်ရန်"],
    ["5️⃣ ငွေလွှဲအကောင့်", "6️⃣ Admin ကိုဆက်သွယ်ရန်"]
]
reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# --- Handlers ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        MAIN_MENU_TEXT,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def handle_owner_reply(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    """Helper to handle replies from the owner to forwarded messages."""
    if update.effective_chat.id == OWNER_ID and update.message.reply_to_message:
        reply_to = update.message.reply_to_message
        try:
            # Extract User ID from the header of the forwarded message
            header = reply_to.text or reply_to.caption
            if header and "(" in header and "):" in header:
                target_user_id = int(header.split("(")[-1].split(")")[0])
                
                # Send text, photo, or sticker back to the user
                if update.message.text:
                    await context.bot.send_message(chat_id=target_user_id, text=f"💬 *Admin:* {update.message.text}", parse_mode='Markdown')
                elif update.message.photo:
                    await context.bot.send_photo(chat_id=target_user_id, photo=update.message.photo[-1].file_id, caption=f"💬 *Admin:* {update.message.caption or ''}", parse_mode='Markdown')
                elif update.message.sticker:
                    await context.bot.send_sticker(chat_id=target_user_id, sticker=update.message.sticker.file_id)
                
                await update.message.reply_text("✅ Reply sent to customer.")
                return True
        except Exception as e:
            print(f"Error sending owner reply: {e}")
            await update.message.reply_text("❌ Error: Could not send reply.")
    return False

async def handle_all_messages(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    chat_id = update.effective_chat.id
    message = update.message
    
    # 1. Check if it's a reply from the owner
    if await handle_owner_reply(update, context):
        return

    # 2. Forward EVERYTHING to the owner
    try:
        header = f"📩 *New Update from* @{user.username or 'No Username'} ({user.id}):"
        if message.text:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"{header}\n\n{message.text}", parse_mode='Markdown')
        elif message.photo:
            await context.bot.send_photo(chat_id=OWNER_ID, photo=message.photo[-1].file_id, caption=f"{header}\n\n{message.caption or '[Photo]'}", parse_mode='Markdown')
        elif message.sticker:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"{header}\n\n[Sent a Sticker]", parse_mode='Markdown')
            await context.bot.send_sticker(chat_id=OWNER_ID, sticker=message.sticker.file_id)
        elif message.voice:
            await context.bot.send_voice(chat_id=OWNER_ID, voice=message.voice.file_id, caption=header, parse_mode='Markdown')
        else:
            await context.bot.send_message(chat_id=OWNER_ID, text=f"{header}\n\n[Sent an unsupported message type]", parse_mode='Markdown')
    except Exception as e:
        print(f"Forwarding error: {e}")

    # 3. Bot Menu & Response Logic
    text = message.text or ""
    
    if "1️⃣" in text or "Diamond Price List" in text:
        await message.reply_text(get_package_list_text(), parse_mode='Markdown')
    elif "2️⃣" in text or "Special Pass" in text:
        text_pass = "2️⃣ *Special Pass*\n\n🔹 25. Weekly Pass — 6,500 Ks\n🔹 26. Twilight Pass — 34,200 Ks\n\nဝယ်ယူလိုသော Package ၏ *နံပါတ်* ကို ပို့ပေးပါ။"
        await message.reply_text(text_pass, parse_mode='Markdown')
    elif "3️⃣" in text or "Double Diamond" in text:
        text_double = "3️⃣ *Double Diamond*\n\n🔹 27. 50+50 — 3,300 Ks\n🔹 28. 150+150 — 10,000 Ks\n🔹 29. 250+250 — 16,000 Ks\n🔹 30. 500+500 — 32,700 Ks\n\nဝယ်ယူလိုသော Package ၏ *နံပါတ်* ကို ပို့ပေးပါ။"
        await message.reply_text(text_double, parse_mode='Markdown')
    elif "4️⃣" in text or "Order တင်ရန်" in text:
        await message.reply_text(get_package_list_text(), parse_mode='Markdown')
    elif "5️⃣" in text or "ငွေလွှဲအကောင့်" in text:
        await message.reply_text(PAYMENT_INFO, parse_mode='Markdown')
    elif "6️⃣" in text or "Admin" in text:
        await message.reply_text(ADMIN_INFO, parse_mode='Markdown')
    
    elif text.isdigit() and text in DIAMOND_PACKAGES:
        name, price = DIAMOND_PACKAGES[text]
        response = (
            f"✅ *Selected Package:* {name}\n"
            f"💰 *Price:* {price}\n\n"
            "🛒 *Order တင်ရန် အောက်ပါတို့ကို ပို့ပေးပါ*\n\n"
            "1. ငွေလွှဲ Screenshot\n"
            "2. Game ID\n"
            "3. Zone ID\n"
            "4. Telegram Username\n\n"
            "5️⃣ *ငွေလွှဲအကောင့်*\n\n"
            "💳 *Wave Money*\n"
            "09 671893302\n"
            "SanJay Kuu Mar\n\n"
            "💳 *KBZPay*\n"
            "09893696504\n"
            "Mg Aye Chan Aung"
        )
        await message.reply_text(response, parse_mode='Markdown')
    else:
        # ALWAYS REPLY to confirm receipt
        await message.reply_text(
            "မင်္ဂလာပါ! လူကြီးမင်း၏ မက်ဆေ့ချ်ကို လက်ခံရရှိပါသည်။ Admin မှ မကြာမီ ပြန်လည်ဖြေကြားပေးပါမည်။\n\n"
            "Menu ကိုကြည့်လိုပါက /start ကိုနှိပ်ပါ။",
            reply_markup=reply_markup
        )

def main():
    print("Starting Ryan Official Diamond Store Bot...")
    application = Application.builder().token(TOKEN).build()

    # Handlers
    application.add_handler(CommandHandler("start", start))
    # Handle all messages (text, photo, sticker, voice, etc.)
    application.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_all_messages))

    print("Bot is now online and listening for ALL messages!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
