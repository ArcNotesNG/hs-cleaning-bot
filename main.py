import os
import threading
import re
from urllib.parse import quote
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update
from telegram import InlineKeyboardButton
from telegram import InlineKeyboardMarkup
from telegram.ext import Application
from telegram.ext import CommandHandler
from telegram.ext import MessageHandler
from telegram.ext import CallbackQueryHandler
from telegram.ext import filters
from telegram.ext import ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
WA_NUM = "2348076446822"
PHONE = "+2348076446822"
COMPANY = "H&S CLEANING AND FUMIGATION SERVICES LTD"
OWNER_ID = 8970781718
BANK = "OPay / PalmPay"
ACC_NUM = "8076446822"
ACC_NAME = "Dare Samuel Olusegun"

def wa_link(text):
    return "https://wa.me/" + WA_NUM + "?text=" + quote(text)

WA_LINK = wa_link("Hello HS Cleaning, I want to book")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"HS Bot is running!")
    def log_message(self, *args):
        pass

def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

threading.Thread(target=keep_alive, daemon=True).start()

def is_sunday(text):
    low = text.lower()
    if "sunday" in low:
        return True
    if "tomorrow" in low:
        d = datetime.now() + timedelta(days=1)
        return d.weekday() == 6
    for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(text.strip(), fmt)
            return dt.weekday() == 6
        except:
            continue
    return False

def kb_main():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👉 Services & Prices", callback_data="services")],
        [InlineKeyboardButton("👉 Book Cleaning", callback_data="book")],
        [InlineKeyboardButton("👉 Payment Details", callback_data="payment")],
        [InlineKeyboardButton("👉 Chat on WhatsApp", url=WA_LINK)],
        [InlineKeyboardButton("👉 Call Us", callback_data="call")],
        [InlineKeyboardButton("👉 About Us", callback_data="about")],
    ])

def kb_services():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👉 House Cleaning", callback_data="svc_house")],
        [InlineKeyboardButton("👉 Office Cleaning", callback_data="svc_office")],
        [InlineKeyboardButton("👉 Fumigation", callback_data="svc_fumigation")],
        [InlineKeyboardButton("👉 Sofa / Carpet", callback_data="svc_sofa")],
        [InlineKeyboardButton("👉 After Construction", callback_data="svc_construction")],
        [InlineKeyboardButton("👉 Building Washing", callback_data="svc_building_wash")],
        [InlineKeyboardButton("👉 Deep Toilet / Kitchen", callback_data="svc_deep")],
        [InlineKeyboardButton("👉 Payment Details", callback_data="payment")],
        [InlineKeyboardButton("👉 Book Now", callback_data="book")],
        [InlineKeyboardButton("👉 Main Menu", callback_data="menu")],
    ])

def kb_book():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👉 House Cleaning", callback_data="book_house")],
        [InlineKeyboardButton("👉 Office Cleaning", callback_data="book_office")],
        [InlineKeyboardButton("👉 Fumigation", callback_data="book_fumigation")],
        [InlineKeyboardButton("👉 Sofa / Carpet", callback_data="book_sofa")],
        [InlineKeyboardButton("👉 After Construction", callback_data="book_construction")],
        [InlineKeyboardButton("👉 Building Washing", callback_data="book_building_wash")],
        [InlineKeyboardButton("👉 Deep Toilet / Kitchen", callback_data="book_deep")],
        [InlineKeyboardButton("👉 Main Menu", callback_data="menu")],
    ])

def kb_back():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👉 Payment Details", callback_data="payment")],
        [InlineKeyboardButton("👉 Book Now", callback_data="book")],
        [InlineKeyboardButton("👉 Main Menu", callback_data="menu")],
    ])

def kb_pay():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👉 Copy Account Number", callback_data="copy_account")],
        [InlineKeyboardButton("👉 I Have Sent My Receipt", callback_data="receipt_sent")],
        [InlineKeyboardButton("👉 Book Now", callback_data="book")],
        [InlineKeyboardButton("👉 Send Receipt on WhatsApp", url=WA_LINK)],
        [InlineKeyboardButton("👉 Main Menu", callback_data="menu")],
    ])

def kb_sunday():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👉 Call Us", callback_data="call")],
        [InlineKeyboardButton("👉 Chat on WhatsApp", url=WA_LINK)],
        [InlineKeyboardButton("👉 Pick Another Day", callback_data="book")],
        [InlineKeyboardButton("👉 Main Menu", callback_data="menu")],
    ])

def pay_text():
    t = "PAYMENT DETAILS - H&S CLEANING\n\n"
    t += "Pay upfront to confirm booking:\n\n"
    t += "Bank: " + BANK + "\n"
    t += "Account Number: " + ACC_NUM + "\n"
    t += "Account Name: " + ACC_NAME + "\n\n"
    t += "1. Pay 50% upfront to book date\n"
    t += "2. Send receipt photo HERE and on WhatsApp\n"
    t += "3. Pay balance after cleaning\n\n"
    t += "Date NOT confirmed until upfront is received."
    return t

SERVICES = {}
SERVICES["svc_house"] = (
    "HOUSE CLEANING - FIXED PRICE\n\n"
    "Self Contained: N35,000\n"
    "2 Bedroom: N55,000\n"
    "3 Bedroom: N75,000\n"
    "4 Bedroom: N95,000\n"
    "Duplex / 5 Bedroom: N120,000\n\n"
    "Chemical: We use Sulvet for cleaning.\n"
    "Normally 1 keg is enough.\n"
    "If 2 kegs is needed, extra cost.\n\n"
    "Extra charges if place is very rough."
)
SERVICES["svc_office"] = (
    "OFFICE CLEANING\n\n"
    "Small Office: N30,000 / visit\n"
    "Medium Office: N50,000 / visit\n"
    "Monthly: From N120,000 / month\n\n"
    "If 2 kegs is needed, extra cost."
)
SERVICES["svc_fumigation"] = (
    "FUMIGATION - Cockroach, Rats, Mosquitoes\n\n"
    "Self Contained: N15,000\n"
    "2 Bedroom: N30,000\n"
    "3 Bedroom: N40,000\n"
    "4 Bedroom: N55,000\n"
    "Full House: N70,000+\n\n"
    "Safe chemicals. 1 Month Guarantee."
)
SERVICES["svc_sofa"] = (
    "SOFA / CARPET / MATTRESS\n\n"
    "3-Seater Sofa: N25,000\n"
    "Full Sofa Set: N45,000\n"
    "Carpet: N15,000 - N35,000\n"
    "Mattress: N20,000"
)
SERVICES["svc_construction"] = (
    "AFTER CONSTRUCTION CLEANING\n\n"
    "Price: From N70,000\n\n"
    "If 2 kegs is needed, extra cost."
)
SERVICES["svc_building_wash"] = (
    "BUILDING WASHING - Already Living\n\n"
    "We wash walls, toilets, tiles, floors.\n"
    "Toilets become WHITE again.\n\n"
    "Price: From N40,000\n\n"
    "If 2 kegs is needed, extra cost."
)
SERVICES["svc_deep"] = (
    "DEEP TOILET & KITCHEN CLEANING\n\n"
    "Price: From N20,000\n\n"
    "If 2 kegs is needed, extra cost."
)

BOOK_MAP = {
    "book_house": "House Cleaning",
    "book_office": "Office Cleaning",
    "book_fumigation": "Fumigation",
    "book_sofa": "Sofa Cleaning",
    "book_construction": "After Construction",
    "book_building_wash": "Building Washing",
    "book_deep": "Deep Cleaning",
}

SVC_TO_BOOK = {
    "svc_house": "book_house",
    "svc_office": "book_office",
    "svc_fumigation": "book_fumigation",
    "svc_sofa": "book_sofa",
    "svc_construction": "book_construction",
    "svc_building_wash": "book_building_wash",
    "svc_deep": "book_deep",
}

SUB_OPTIONS = {
    "book_house": [
        ("Self Contained - N35,000", "sub_house_self"),
        ("2 Bedroom - N55,000", "sub_house_2bed"),
        ("3 Bedroom - N75,000", "sub_house_3bed"),
        ("4 Bedroom - N95,000", "sub_house_4bed"),
        ("Duplex / 5 Bedroom - N120,000", "sub_house_duplex"),
    ],
    "book_office": [
        ("Small Office - N30,000 / visit", "sub_office_small"),
        ("Medium Office - N50,000 / visit", "sub_office_medium"),
        ("Monthly - From N120,000 / month", "sub_office_monthly"),
    ],
    "book_fumigation": [
        ("Self Contained - N15,000", "sub_fum_self"),
        ("2 Bedroom - N30,000", "sub_fum_2bed"),
        ("3 Bedroom - N40,000", "sub_fum_3bed"),
        ("4 Bedroom - N55,000", "sub_fum_4bed"),
        ("Full House - N70,000+", "sub_fum_full"),
    ],
    "book_sofa": [
        ("3-Seater Sofa - N25,000", "sub_sofa_3seater"),
        ("Full Sofa Set - N45,000", "sub_sofa_full"),
        ("Carpet - N15,000 - N35,000", "sub_sofa_carpet"),
        ("Mattress - N20,000", "sub_sofa_mattress"),
    ],
    "book_construction": [
        ("After Construction - From N70,000", "sub_cons_std"),
    ],
    "book_building_wash": [
        ("Building Washing - From N40,000", "sub_build_std"),
    ],
    "book_deep": [
        ("Deep Toilet & Kitchen - From N20,000", "sub_deep_std"),
    ],
}

SUB_LABEL = {}
for _k, _lst in SUB_OPTIONS.items():
    for _label, _cb in _lst:
        SUB_LABEL[_cb] = _label

def kb_sub(book_key):
    rows = []
    for label, cb in SUB_OPTIONS.get(book_key, []):
        rows.append([InlineKeyboardButton("👉 " + label, callback_data=cb)])
    rows.append([InlineKeyboardButton("👉 Main Menu", callback_data="menu")])
    return InlineKeyboardMarkup(rows)

def kb_service_book(svc_key):
    book_key = SVC_TO_BOOK.get(svc_key, "book")
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👉 Book This Service", callback_data=book_key)],
        [InlineKeyboardButton("👉 Payment Details", callback_data="payment")],
        [InlineKeyboardButton("👉 Services & Prices", callback_data="services")],
        [InlineKeyboardButton("👉 Main Menu", callback_data="menu")],
    ])

async def start(update, context):
    context.user_data.clear()
    msg = "Welcome to " + COMPANY + "\n\n"
    msg += "We make your home clean and fresh.\n"
    msg += "Lagos & Ibadan - We come to you!\n"
    msg += "Phone: " + PHONE + "\n\n"
    msg += "What do you need today?"
    await update.message.reply_text(msg, reply_markup=kb_main())

async def services_cmd(update, context):
    await update.message.reply_text("Our Services & Prices", reply_markup=kb_services())

async def book_cmd(update, context):
    await update.message.reply_text("BOOKING - Step 1 of 5\nWhat do you need?", reply_markup=kb_book())

async def call_cmd(update, context):
    await update.message.reply_text("Call Us: " + PHONE, reply_markup=kb_back())

async def about_cmd(update, context):
    await update.message.reply_text(
        "About H&S CLEANING AND FUMIGATION SERVICES LTD\n\n"
        "We make your home clean and fresh.\n"
        "We clean houses, offices, sofas, carpets, toilets, kitchens and full buildings in Lagos & Ibadan.\n\n"
        "Why choose us?\n"
        "Trained & trusted staff\n"
        "Safe chemicals - We use Sulvet\n"
        "We come to you\n"
        "1 Month Guarantee on Fumigation\n"
        "Upfront payment to confirm your date\n\n"
        "Phone: +2348076446822\n"
        "We dont work on Sundays.",
        reply_markup=kb_back())

async def button_handler(update, context):
    q = update.callback_query
    await q.answer()
    data = q.data
    if data.startswith("confirm_"):
        if q.from_user.id != OWNER_ID:
            await q.message.reply_text("Only owner can confirm.")
            return
        cid = int(data.split("_")[1])
        try:
            await context.bot.send_message(chat_id=cid, text="PAYMENT RECEIVED! Booking CONFIRMED. We will call you.")
            await q.message.reply_text("Done! Customer told: Payment Received.")
        except Exception as e:
            await q.message.reply_text("Could not send to customer: " + str(e))
        return
    if data.startswith("reject_"):
        if q.from_user.id != OWNER_ID:
            await q.message.reply_text("Only owner can do this.")
            return
        cid = int(data.split("_")[1])
        await context.bot.send_message(chat_id=cid, text="Payment NOT confirmed. Send clearer receipt photo.")
        await q.message.reply_text("Done! Customer told to resend.")
        return
    if data == "menu":
        await q.message.reply_text("Main Menu", reply_markup=kb_main())
        return
    if data == "services":
        await q.message.reply_text("Services", reply_markup=kb_services())
        return
    if data == "payment":
        await q.message.reply_text(pay_text(), reply_markup=kb_pay())
        return
    if data == "copy_account":
        msg = "Account: " + ACC_NUM + "\nBank: " + BANK + "\nName: " + ACC_NAME
        await q.message.reply_text(msg, reply_markup=kb_pay())
        return
    if data == "receipt_sent":
        await q.message.reply_text("Thank you! Receipt noted. We will confirm shortly.")
        u = q.from_user
        uname = "@" + u.username if u.username else "No username"
        s = context.user_data.get("service", "")
        sub = context.user_data.get("subtype", "")
        n = context.user_data.get("name", "")
        loc = context.user_data.get("location", "")
        d = context.user_data.get("date", "")
        ph = context.user_data.get("phone", "")
        msg = "CUSTOMER SAYS: I HAVE SENT RECEIPT!\n"
        msg += "Service: " + s + "\nType: " + sub + "\nName: " + n + "\nLocation: " + loc + "\n"
        msg += "Date: " + d + "\nPhone: " + ph + "\nTelegram: " + uname
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("👉 Payment Received", callback_data="confirm_" + str(u.id))],
            [InlineKeyboardButton("👉 Receipt Not Clear", callback_data="reject_" + str(u.id))],
        ])
        await context.bot.send_message(chat_id=OWNER_ID, text=msg, reply_markup=kb)
        return
    if data in SERVICES:
        await q.message.reply_text(SERVICES[data], reply_markup=kb_service_book(data))
        return
    if data == "call":
        await q.message.reply_text("Call Us: " + PHONE, reply_markup=kb_back())
        return
    if data == "about":
        await q.message.reply_text("About H&S CLEANING AND FUMIGATION SERVICES LTD\n\nWe make your home clean and fresh.\nWe clean houses, offices, sofas, carpets, toilets, kitchens and full buildings in Lagos & Ibadan.\n\nWhy choose us?\nTrained & trusted staff\nSafe chemicals - We use Sulvet\nWe come to you\n1 Month Guarantee on Fumigation\nUpfront payment to confirm your date\n\nPhone: +2348076446822\nWe dont work on Sundays.", reply_markup=kb_back())
        return
    if data == "book":
        await q.message.reply_text("BOOKING - Step 1", reply_markup=kb_book())
        return
    if data in SUB_LABEL:
        context.user_data["subtype"] = SUB_LABEL[data]
        context.user_data["booking_step"] = "name"
        await q.message.reply_text("You selected: " + context.user_data.get("service", "") + "\n" + SUB_LABEL[data] + "\nWhat is your full name?")
        return
    if data in BOOK_MAP:
        context.user_data["service"] = BOOK_MAP[data]
        context.user_data["book_key"] = data
        context.user_data["subtype"] = ""
        await q.message.reply_text("You selected: " + BOOK_MAP[data] + "\nPick one:", reply_markup=kb_sub(data))
        return

async def handle_message(update, context):
    text = update.message.text.strip()
    low = text.lower()
    step = context.user_data.get("booking_step")
    if low in ["hi", "hello", "hey", "menu", "start"]:
        context.user_data.clear()
        await update.message.reply_text("Welcome back to H&S", reply_markup=kb_main())
        return
    if "payment" in low or "account" in low or "pay" in low:
        await update.message.reply_text(pay_text(), reply_markup=kb_pay())
        return
    if low in ["i have sent it", "i sent it", "sent", "i have paid", "i paid"]:
        await update.message.reply_text("Thank you! Receipt noted. We will confirm shortly.")
        u = update.message.from_user
        uname = "@" + u.username if u.username else "No username"
        s = context.user_data.get("service", "")
        sub = context.user_data.get("subtype", "")
        n = context.user_data.get("name", "")
        loc = context.user_data.get("location", "")
        d = context.user_data.get("date", "")
        ph = context.user_data.get("phone", "")
        msg = "CUSTOMER SAYS: I HAVE SENT RECEIPT!\n"
        msg += "Service: " + s + "\nType: " + sub + "\nName: " + n + "\nLocation: " + loc + "\n"
        msg += "Date: " + d + "\nPhone: " + ph + "\nTelegram: " + uname
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("👉 Payment Received", callback_data="confirm_" + str(u.id))],
            [InlineKeyboardButton("👉 Receipt Not Clear", callback_data="reject_" + str(u.id))],
        ])
        await context.bot.send_message(chat_id=OWNER_ID, text=msg, reply_markup=kb)
        return
    if step == "name":
        context.user_data["name"] = text
        context.user_data["booking_step"] = "location"
        await update.message.reply_text("Step 3 - What is your location / address?")
        return
    if step == "location":
        context.user_data["location"] = text
        context.user_data["booking_step"] = "date"
        await update.message.reply_text("Step 4 - When do you want us to come? We dont work Sundays.")
        return
    if step == "date":
        if is_sunday(text):
            await update.message.reply_text("Sorry, we dont work Sundays.", reply_markup=kb_sunday())
            return
        context.user_data["date"] = text
        context.user_data["booking_step"] = "phone"
        await update.message.reply_text("Step 5 - What is your phone number?")
        return
    if step == "phone":
        digits = re.sub(r"\D", "", text)
        if len(digits) < 10:
            await update.message.reply_text("That number looks wrong. Type again.")
            return
        context.user_data["phone"] = text
        context.user_data["booking_step"] = None
        s = context.user_data.get("service", "")
        sub = context.user_data.get("subtype", "")
        n = context.user_data.get("name", "")
        loc = context.user_data.get("location", "")
        d = context.user_data.get("date", "")
        ph = context.user_data.get("phone", "")
        msg = "BOOKING RECEIVED! Thank you " + n + "\n"
        msg += "Service: " + s + "\nType: " + sub + "\nLocation: " + loc + "\nDate: " + d + "\nPhone: " + ph + "\n\n"
        msg += pay_text()
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("👉 I Have Sent My Receipt", callback_data="receipt_sent")],
            [InlineKeyboardButton("👉 Send Receipt on WhatsApp", url=wa_link("Hello HS Cleaning, I just booked " + s + " - " + sub + " in " + loc))],
            [InlineKeyboardButton("👉 Main Menu", callback_data="menu")],
        ])
        await update.message.reply_text(msg, reply_markup=kb)
        u = update.message.from_user
        uname = "@" + u.username if u.username else "No username"
        omsg = "NEW BOOKING!\nService: " + s + "\nType: " + sub + "\nName: " + n + "\nLocation: " + loc + "\nDate: " + d + "\nPhone: " + ph + "\nTelegram: " + uname
        await context.bot.send_message(chat_id=OWNER_ID, text=omsg)
        return
    await update.message.reply_text("Hello! Welcome to H&S", reply_markup=kb_main())

async def handle_photo(update, context):
    try:
        u = update.message.from_user
        uname = "@" + u.username if u.username else "No username"
        name = context.user_data.get("name", "Customer")
        service = context.user_data.get("service", "")
        sub = context.user_data.get("subtype", "")
        loc = context.user_data.get("location", "")
        d = context.user_data.get("date", "")
        ph = context.user_data.get("phone", "")
        await update.message.reply_text("Receipt received! Thank you. We will confirm shortly.")
        cap = "NEW PAYMENT RECEIPT!\nName: " + name + "\nService: " + service + "\nType: " + sub + "\nLocation: " + loc + "\nDate: " + d + "\nPhone: " + ph + "\nTelegram: " + uname
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("👉 Payment Received", callback_data="confirm_" + str(u.id))],
            [InlineKeyboardButton("👉 Receipt Not Clear", callback_data="reject_" + str(u.id))],
        ])
        await context.bot.send_photo(chat_id=OWNER_ID, photo=update.message.photo[-1].file_id, caption=cap, reply_markup=kb)
    except Exception as e:
        print("Photo error: " + str(e))

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("services", services_cmd))
    app.add_handler(CommandHandler("book", book_cmd))
    app.add_handler(CommandHandler("call", call_cmd))
    app.add_handler(CommandHandler("about", about_cmd))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    print("HS Bot is running...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
