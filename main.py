import os
import threading
import re
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
WHATSAPP_NUMBER = "2348076446822"
WHATSAPP_LINK = "https://wa.me/2348076446822?text=Hello%20H%26S%20Cleaning,%20I%20want%20to%20book"
PHONE_NUMBER = "+2348076446822"
COMPANY = "H&S CLEANING AND FUMIGATION SERVICES LTD"

OWNER_ID = 8970781718
BANK_NAME = "OPay / PalmPay"
ACCOUNT_NUMBER = "8076446822"
ACCOUNT_NAME = "Dare Samuel Olusegun"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"H&S Bot is running!")
    def log_message(self, *args):
        pass

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=keep_alive, daemon=True).start()

def is_sunday(text):
    low = text.lower()
    if "sunday" in low or "sun " in low or low.strip() == "sun":
        return True
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d", "%d %B %Y", "%d %b %Y", "%d %B", "%d %b"):
        try:
            dt = datetime.strptime(text.strip(), fmt)
            if dt.year == 1900:
                dt = dt.replace(year=datetime.now().year)
            if dt.weekday() == 6:
                return True
            return False
        except:
            continue
    if "tomorrow" in low:
        from datetime import timedelta
        if (datetime.now() + timedelta(days=1)).weekday() == 6:
            return True
    return False

def sunday_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📞 Call Us", callback_data="call")],
        [InlineKeyboardButton("💬 Chat on WhatsApp", url=WHATSAPP_LINK)],
        [InlineKeyboardButton("📅 Pick Another Day", callback_data="book")],
        [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")],
    ])

def main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🧹 Our Services & Prices", callback_data="services")],
        [InlineKeyboardButton("📅 Book Cleaning / Fumigation", callback_data="book")],
        [InlineKeyboardButton("💰 Payment Details", callback_data="payment")],
        [InlineKeyboardButton("💬 Chat on WhatsApp", url=WHATSAPP_LINK)],
        [InlineKeyboardButton("📞 Call Us", callback_data="call")],
        [InlineKeyboardButton("⭐ Reviews / About Us", callback_data="about")],
    ])

def services_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🏠 House Cleaning", callback_data="svc_house")],
        [InlineKeyboardButton("🏢 Office Cleaning", callback_data="svc_office")],
        [InlineKeyboardButton("🪳 Fumigation - Cockroach / Rats", callback_data="svc_fumigation")],
        [InlineKeyboardButton("🛋️ Sofa / Carpet / Mattress", callback_data="svc_sofa")],
        [InlineKeyboardButton("🏗️ After Construction Cleaning", callback_data="svc_construction")],
        [InlineKeyboardButton("🏠 Building Washing - Already Living", callback_data="svc_building_wash")],
        [InlineKeyboardButton("🚽 Deep Toilet / Kitchen Cleaning", callback_data="svc_deep")],
        [InlineKeyboardButton("💰 Payment Details", callback_data="payment")],
        [InlineKeyboardButton("📅 Book Now", callback_data="book")],
        [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")],
    ])

def book_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🏠 House Cleaning", callback_data="book_house")],
        [InlineKeyboardButton("🏢 Office Cleaning", callback_data="book_office")],
        [InlineKeyboardButton("🪳 Fumigation", callback_data="book_fumigation")],
        [InlineKeyboardButton("🛋️ Sofa / Carpet Cleaning", callback_data="book_sofa")],
        [InlineKeyboardButton("🏗️ After Construction", callback_data="book_construction")],
        [InlineKeyboardButton("🏠 Building Washing - Already Living", callback_data="book_building_wash")],
        [InlineKeyboardButton("🚽 Deep Toilet / Kitchen", callback_data="book_deep")],
        [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")],
    ])

def back_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💰 Payment Details", callback_data="payment")],
        [InlineKeyboardButton("📅 Book Now", callback_data="book")],
        [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")],
    ])

def payment_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📋 Tap To Copy Account Number", callback_data="copy_account")],
        [InlineKeyboardButton("✅ I Have Sent My Receipt", callback_data="receipt_sent")],
        [InlineKeyboardButton("📅 Book Now", callback_data="book")],
        [InlineKeyboardButton("💬 Send Receipt on WhatsApp", url=WHATSAPP_LINK)],
        [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")],
    ])

def payment_text():
    return f"💰 *PAYMENT DETAILS - H&S CLEANING*\n\nTo confirm your booking, please pay upfront:\n\n*Bank:* {BANK_NAME}\n*Account Number:* Tap to copy 👇\n`{ACCOUNT_NUMBER}`\n*Account Name:* {ACCOUNT_NAME}\n\n*How it works:*\n1. Pay 50% upfront to book your date\n2. Tap the account number above to copy it\n3. Send your receipt photo HERE in this chat AND on WhatsApp: {PHONE_NUMBER}\n4. Pay balance after cleaning is done\n\n⚠️ Your date is NOT confirmed until upfront payment is received."

SERVICES = {
    "svc_house": "🏠 *HOUSE CLEANING - FIXED PRICE*\n\nWe clean your full house - rooms, parlour, kitchen, toilets, windows.\n\n*FIXED PRICE:*\n• Self Contained: ₦35,000\n• 2 Bedroom Flat: ₦55,000\n• 3 Bedroom Flat: ₦75,000\n• 4 Bedroom Flat: ₦95,000\n• Duplex / 5 Bedroom: ₦120,000\n\n*Chemical For Cleaning:*\n• We use Sulvet chemical for cleaning.\n• Normally 1 keg is enough.\n• ⚠️ If 2 kegs of chemical is needed, there will be extra cost. We will tell you before we start.\n\n⚠️ *Note:* Additional charges may apply if the place is very rough / dirty. We will tell you before we start.\n\nWe bring our own chemicals and machines. You just relax.",
    "svc_office": "🏢 *OFFICE CLEANING*\n\nDaily / Weekly / Monthly cleaning for shops, schools, churches, companies.\n\n*Price:*\n• Small Office: ₦30,000 / visit\n• Medium Office: ₦50,000 / visit\n• Monthly Contract: From ₦120,000 / month\n\nWe clean desks, floors, toilets, windows, and take out trash.\n\n⚠️ If 2 kegs of chemical is needed, there will be extra cost.\n⚠️ Additional charges if office is very rough.",
    "svc_fumigation": "🪳 *FUMIGATION - COCKROACH, RATS, MOSQUITOES, BEDBUGS*\n\nWe kill cockroaches, rats, mosquitoes, ants, bedbugs, termites.\n\n*Price:*\n• Self Contained: ₦15,000\n• 2 Bedroom: ₦30,000\n• 3 Bedroom: ₦40,000\n• 4 Bedroom: ₦55,000\n• Full House / Office: ₦70,000+\n\nSafe chemicals. No smell after 2 hours. 1 Month Guarantee - if they come back, we come back FREE.\n\n⚠️ Additional charges if infestation is very bad.",
    "svc_sofa": "🛋️ *SOFA / CARPET / MATTRESS CLEANING*\n\nWe wash and dry your sofa, carpet, mattress, curtains.\n\n*Price:*\n• 3-Seater Sofa: ₦25,000\n• Full Sofa Set: ₦45,000\n• Carpet: ₦15,000 - ₦35,000\n• Mattress: ₦20,000\n\nYour sofa will look new again. Dries same day.\n\n⚠️ Additional charges if very dirty / stained.",
    "svc_construction": "🏗️ *AFTER CONSTRUCTION CLEANING*\n\nJust finished building? We remove cement, paint, dust and make it ready to move in.\n\n*Price:* From ₦70,000 depending on size.\n\n⚠️ If 2 kegs of chemical is needed, there will be extra cost.\nCall us for free inspection. Additional charges if very rough.",
    "svc_building_wash": "🏠 *BUILDING WASHING - FOR HOUSES ALREADY LIVING IN*\n\nYou are already living in the house but it is dirty? We wash it for you!\n\nWe wash:\n• Walls - inside and outside\n• Toilets / Closet - we make it WHITE again ✨\n• Tiles, Bathroom, Kitchen\n• Floors, Windows\n\n*Price:* From ₦40,000 depending on size of house.\n\nYour house will look like new again, even though you are living inside.\n\n⚠️ If 2 kegs of chemical is needed, there will be extra cost.\n⚠️ Additional charges if very dirty.",
    "svc_deep": "🚽 *DEEP TOILET & KITCHEN CLEANING*\n\nWe remove stains, germs, bad smell from toilets, tiles, kitchen, sink.\n\n*Price:* From ₦20,000\n\nPerfect for move-in, party, or weekend cleaning.\n\n⚠️ If 2 kegs of chemical is needed, there will be extra cost.",
}

BOOK_MAP = {
    "book_house": "House Cleaning",
    "book_office": "Office Cleaning",
    "book_fumigation": "Fumigation",
    "book_sofa": "Sofa Cleaning",
    "book_construction": "After Construction",
    "book_building_wash": "Building Washing",
    "book_deep": "Deep Cleaning",
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        f"Welcome to *{COMPANY}* 🧹✨\n\nWe make your home and office clean, fresh and germ-free.\n\n📍 Lagos & Ibadan - We come to you!\n📞 +2348076446822\n\nWhat do you need today? Tap below 👇",
        parse_mode="Markdown", reply_markup=main_keyboard()
    )

async def services_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🧹 *Our Services & Prices*\n\nTap any service to see price 👇", parse_mode="Markdown", reply_markup=services_keyboard())

async def book_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📅 *BOOKING - Step 1 of 5*\n\nWhat do you need? Just tap one 👇\n\n⚠️ Note: We don't work on Sundays.", parse_mode="Markdown", reply_markup=book_keyboard())

async def call_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"📞 *Call Us Now*\n\nPhone: {PHONE_NUMBER}\nWhatsApp: {PHONE_NUMBER}\n\nMonday - Saturday, 7am - 7pm.", parse_mode="Markdown", reply_markup=back_keyboard())

async def about_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("⭐ *About H&S*\n\nProfessional cleaning company in Lagos & Ibadan.\n\n✅ Trained staff\n✅ Safe chemicals\n✅ 1 Month Guarantee on Fumigation\n✅ Same Day Service\n\n📞 +2348076446822", parse_mode="Markdown", reply_markup=back_keyboard())

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    # OWNER ONLY - Confirm Payment Received
    if data.startswith("confirm_"):
        # Only owner can tap this
        if query.from_user.id != OWNER_ID:
            await query.message.reply_text("Sorry, only H&S owner can confirm payment.")
            return
        try:
            customer_id = int(data.split("_")[1])
        except:
            await query.message.reply_text("Error: could not find customer.")
            return
        # Send to customer
        try:
            await context.bot.send_message(chat_id=customer_id, text="✅ *PAYMENT RECEIVED!*\n\nThank you 🙏 We have received your payment.\n\nYour booking is now *CONFIRMED* ✅\n\nWe will call you to confirm your date and time. Please keep your phone close.\n\nFor any question, call us: +2348076446822\n\nThank you for choosing H&S Cleaning! 🧹✨", parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("💬 Chat on WhatsApp", url=WHATSAPP_LINK)],[InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")]]))
            await query.message.reply_text("✅ Done! Customer has been told: Payment Received, Booking Confirmed.")
        except Exception as e:
            await query.message.reply_text(f"❌ Could not send to customer. Maybe they blocked bot or have not started bot. Error: {e}\n\nPlease call / WhatsApp them directly.")
        return
    if data.startswith("reject_"):
        if query.from_user.id != OWNER_ID:
            await query.message.reply_text("Sorry, only H&S owner can do this.")
            return
        try:
            customer_id = int(data.split("_")[1])
        except:
            return
        try:
            await context.bot.send_message(chat_id=customer_id, text="⚠️ *PAYMENT NOT CONFIRMED*\n\nSorry, we could not confirm your receipt. Please check and send a clearer receipt photo HERE and on WhatsApp: +2348076446822\n\nOr call us: +2348076446822", parse_mode="Markdown")
            await query.message.reply_text("Done! Customer told to resend clearer receipt.")
        except Exception as e:
            await query.message.reply_text(f"Could not send to customer: {e}")
        return
    if data == "menu":
        await query.message.reply_text("Main Menu 👇", reply_markup=main_keyboard()); return
    if data == "services":
        await query.message.reply_text("🧹 *Our Services & Prices*\n\nTap any service to see price 👇", parse_mode="Markdown", reply_markup=services_keyboard()); return
    if data == "payment":
        await query.message.reply_text(payment_text(), parse_mode="Markdown", reply_markup=payment_keyboard()); return
    if data == "copy_account":
        await query.message.reply_text(f"Tap the number below to copy it:\n`{ACCOUNT_NUMBER}`\n\nBank: {BANK_NAME}\nName: {ACCOUNT_NAME}", parse_mode="Markdown", reply_markup=payment_keyboard()); return
    if data == "receipt_sent":
        await query.message.reply_text(
            "✅ *Thank you! Receipt noted.*\n\nWe have received your message that you have sent your receipt. 🙏\n\nPlease make sure you also sent the receipt photo HERE or on WhatsApp, so we can check it.\n\nWe will confirm your booking shortly. We will call you.",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("💬 Send Receipt on WhatsApp", url=WHATSAPP_LINK)],
                [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")],
            ])
        )
        try:
            user = query.from_user
            username = f"@{user.username}" if user.username else "No username"
            s = context.user_data.get("service", "")
            n = context.user_data.get("name", "")
            loc = context.user_data.get("location", "")
            d = context.user_data.get("date", "")
            ph = context.user_data.get("phone", "")
            await context.bot.send_message(chat_id=OWNER_ID, text=f"✅ *CUSTOMER SAYS: I HAVE SENT MY RECEIPT!*\n\n*Service:* {s}\n*Name:* {n}\n*Location:* {loc}\n*Date:* {d}\n*Phone:* {ph}\n*Telegram:* {username}\n*User ID:* {user.id}\n\nCheck your chat / WhatsApp for their receipt photo and confirm them!\n\n👇 Tap below to tell customer Payment Received:",
                parse_mode="Markdown",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("✅ Payment Received - Confirm Customer", callback_data=f"confirm_{user.id}")],
                    [InlineKeyboardButton("❌ Receipt Not Clear - Ask To Resend", callback_data=f"reject_{user.id}")],
                ])
            )
        except Exception as e:
            print(f"Receipt alert failed: {e}")
        return
    if data in SERVICES:
        await query.message.reply_text(SERVICES[data], parse_mode="Markdown", reply_markup=back_keyboard()); return
    if data == "call":
        await query.message.reply_text(f"📞 *Call Us Now*\n\nPhone: {PHONE_NUMBER}\nWhatsApp: {PHONE_NUMBER}\n\nWe are available Monday - Saturday, 7am - 7pm.\n\nTap Book Now to book.", parse_mode="Markdown", reply_markup=back_keyboard()); return
    if data == "about":
        await query.message.reply_text("⭐ *About H&S*\n\nWe are a professional cleaning company in Lagos & Ibadan.\n\n✅ Trained staff\n✅ Safe chemicals\n✅ We bring our own machines\n✅ 1 Month Guarantee on Fumigation\n✅ Fast - Same day service available\n\n📞 +2348076446822\n\n*Our customers say:*\n\"They cleaned my 3-bedroom in 3 hours, very neat!\" - Mrs. Adebayo, Lekki\n\"No more cockroaches after fumigation!\" - Mr. Chinedu, Ikeja", parse_mode="Markdown", reply_markup=back_keyboard()); return
    if data == "book":
        await query.message.reply_text("📅 *BOOKING - Step 1 of 5*\n\nWhat do you need? Just tap one 👇\n\n⚠️ Note: We don't work on Sundays.", parse_mode="Markdown", reply_markup=book_keyboard()); return
    if data in BOOK_MAP:
        context.user_data["service"] = BOOK_MAP[data]
        context.user_data["booking_step"] = "name"
        await query.message.reply_text(f"✅ You selected: *{BOOK_MAP[data]}*\n\n📅 *Booking - Step 2 of 5*\n\nWhat is your full name?", parse_mode="Markdown"); return

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    low = text.lower()
    step = context.user_data.get("booking_step")
    if low in ["hi","hello","hey","menu","/start","start"]:
        context.user_data.clear()
        await update.message.reply_text(f"Welcome back to *{COMPANY}* 🧹\n\nWhat do you need today?", parse_mode="Markdown", reply_markup=main_keyboard()); return
    if low in ["services","price","prices","price list"]:
        await update.message.reply_text("🧹 *Our Services & Prices* 👇", reply_markup=services_keyboard()); return
    if "payment" in low or "account" in low or "pay" in low or "upfront" in low:
        await update.message.reply_text(payment_text(), parse_mode="Markdown", reply_markup=payment_keyboard()); return
    if low in ["i have sent it","i have sent it.","i sent it","i've sent it","sent","i have sent","receipt sent","i have paid","i paid","i have sent receipt"]:
        await update.message.reply_text(
            "✅ *Thank you! Receipt noted.*\n\nWe have received your message that you have sent your receipt. 🙏\n\nPlease make sure you also sent the receipt photo HERE or on WhatsApp, so we can check it.\n\nWe will confirm your booking shortly.",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("💬 Send Receipt on WhatsApp", url=WHATSAPP_LINK)],
                [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")],
            ])
        )
        try:
            user = update.message.from_user
            username = f"@{user.username}" if user.username else "No username"
            s = context.user_data.get("service", "")
            n = context.user_data.get("name", "")
            loc = context.user_data.get("location", "")
            d = context.user_data.get("date", "")
            ph = context.user_data.get("phone", "")
            await context.bot.send_message(chat_id=OWNER_ID, text=f"✅ *CUSTOMER SAYS: I HAVE SENT MY RECEIPT!*\n\n*Service:* {s}\n*Name:* {n}\n*Location:* {loc}\n*Date:* {d}\n*Phone:* {ph}\n*Telegram:* {username}\n*User ID:* {user.id}\n\nCheck your chat / WhatsApp for their receipt photo and confirm them!\n\n👇 Tap below to tell customer Payment Received:",
                parse_mode="Markdown",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("✅ Payment Received - Confirm Customer", callback_data=f"confirm_{user.id}")],
                    [InlineKeyboardButton("❌ Receipt Not Clear - Ask To Resend", callback_data=f"reject_{user.id}")],
                ])
            )
        except Exception as e:
            print(f"Receipt alert failed: {e}")
        return
    if step == "service":
        context.user_data["service"] = text
        context.user_data["booking_step"] = "name"
        await update.message.reply_text("📅 *Booking - Step 2 of 5*\n\nWhat is your full name?"); return
    if step == "name":
        context.user_data["name"] = text
        context.user_data["booking_step"] = "location"
        await update.message.reply_text("📅 *Booking - Step 3 of 5*\n\nWhat is your location / address?\nExample: Bodija, Ibadan or Lekki Phase 1, Lagos"); return
    if step == "location":
        context.user_data["location"] = text
        context.user_data["booking_step"] = "date"
        await update.message.reply_text("📅 *Booking - Step 4 of 5*\n\nWhen do you want us to come?\nExample: Saturday 10am\n\n⚠️ We don't work on Sundays."); return
    if step == "date":
        if is_sunday(text):
            await update.message.reply_text(
                "❌ *Sorry, we don't work on Sundays.*\n\nWe are closed on Sundays for rest.\n\nPlease pick another day - Monday to Saturday.\n\nFor urgent / special arrangement, please call or WhatsApp us directly:",
                parse_mode="Markdown",
                reply_markup=sunday_keyboard()
            )
            return
        context.user_data["date"] = text
        context.user_data["booking_step"] = "phone"
        await update.message.reply_text("📅 *Booking - Step 5 of 5*\n\nWhat is your phone number?\n\nWe need it to call you to confirm your booking."); return
    if step == "phone":
        digits = re.sub(r"\D", "", text)
        if len(digits) < 10:
            await update.message.reply_text(
                "⚠️ That doesn't look like a phone number.\n\nPlease type your phone number again."
            )
            return
        context.user_data["phone"] = text
        context.user_data["booking_step"] = None
        s = context.user_data.get("service","")
        n = context.user_data.get("name","")
        loc = context.user_data.get("location","")
        d = context.user_data.get("date","")
        ph = context.user_data.get("phone","")
        await update.message.reply_text(
            f"✅ *BOOKING RECEIVED!*\n\nThank you {n} 🙏\n\n*Service:* {s}\n*Location:* {loc}\n*Date:* {d}\n*Phone:* {ph}\n\n" + payment_text() + "\n\n🧾 Please send your payment receipt photo HERE in this chat AND on WhatsApp after payment, then tap *I Have Sent My Receipt* below.",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ I Have Sent My Receipt", callback_data="receipt_sent")],
                [InlineKeyboardButton("💬 Send Receipt on WhatsApp", url=f"https://wa.me/{WHATSAPP_NUMBER}?text=Hello%20H%26S,%20I%20just%20booked%20{s}%20in%20{loc}")],
                [InlineKeyboardButton("⬅️ Main Menu", callback_data="menu")],
            ])
        )
        try:
            user = update.message.from_user
            username = f"@{user.username}" if user.username else "No username"
            await context.bot.send_message(chat_id=OWNER_ID, text=f"🔔 *NEW BOOKING!*\n\n*Service:* {s}\n*Name:* {n}\n*Location:* {loc}\n*Date:* {d}\n*Phone:* {ph}\n*Telegram:* {username}\n*User ID:* {user.id}\n\nCall them now to confirm!", parse_mode="Markdown")
        except Exception as e:
            print(f"Owner alert failed: {e}")
        return
    if "fumigat" in low or "cockroach" in low or "rat" in low or "bedbug" in low:
        await update.message.reply_text(SERVICES["svc_fumigation"], parse_mode="Markdown", reply_markup=back_keyboard()); return
    if "sofa" in low or "carpet" in low or "mattress" in low:
        await update.message.reply_text(SERVICES["svc_sofa"], parse_mode="Markdown", reply_markup=back_keyboard()); return
    if "office" in low:
        await update.message.reply_text(SERVICES["svc_office"], parse_mode="Markdown", reply_markup=back_keyboard()); return
    if "house" in low or "home" in low:
        await update.message.reply_text(SERVICES["svc_house"], parse_mode="Markdown", reply_markup=back_keyboard()); return
    if "price" in low or "how much" in low or "cost" in low:
        await update.message.reply_text("Here are our prices 👇", reply_markup=services_keyboard()); return
    if "book" in low:
        await update.message.reply_text("📅 *Booking - Step 1 of 5*\n\nWhat do you need? Just tap one 👇\n\n⚠️ Note: We don't work on Sundays.", parse_mode="Markdown", reply_markup=book_keyboard()); return
    await update.message.reply_text(f"Hello! Welcome to *{COMPANY}* 🧹\n\nI can help you book cleaning or fumigation.\n\nTap below to see services or book:", parse_mode="Markdown", reply_markup=main_keyboard())

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user = update.message.from_user
        username = f"@{user.username}" if user.username else "No username"
        name = context.user_data.get("name", "Customer")
        service = context.user_data.get("service", "")
        location = context.user_data.get("location", "")
        date = context.user_data.get("date", "")
        phone = context.user_data.get("phone", "")
        await update.message.reply_text(
            "✅ Receipt received! Thank you 🙏\n\nWe have sent it to H&S. We will confirm your booking shortly.\n\nPlease also send it on WhatsApp if you haven't: +2348076446822"
        )
        await context.bot.send_photo(
            chat_id=OWNER_ID,
            photo=update.message.photo[-1].file_id,
            caption=f"🧾 *NEW PAYMENT RECEIPT!*\n\n*Name:* {name}\n*Service:* {service}\n*Location:* {location}\n*Date:* {date}\n*Phone:* {phone}\n*Telegram:* {username}\n*User ID:* {user.id}\n\nCheck and confirm this customer.\n\n👇 Tap below to tell customer Payment Received:",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("✅ Payment Received - Confirm Customer", callback_data=f"confirm_{user.id}")],
                [InlineKeyboardButton("❌ Receipt Not Clear - Ask To Resend", callback_data=f"reject_{user.id}")],
            ])
        )
    except Exception as e:
        print(f"Photo forward failed: {e}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("services", services_cmd))
    app.add_handler(CommandHandler("book", book_cmd))
    app.add_handler(CommandHandler("prices", services_cmd))
    app.add_handler(CommandHandler("call", call_cmd))
    app.add_handler(CommandHandler("about", about_cmd))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    print("H&S Bot is running...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
