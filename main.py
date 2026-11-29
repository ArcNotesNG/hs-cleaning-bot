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
        [InlineKeyboardButton("Services & Prices", callback_data="services")],
        [InlineKeyboardButton("Book Cleaning", callback_data="book")],
        [InlineKeyboardButton("Payment Details", callback_data="payment")],
        [InlineKeyboardButton("Chat on WhatsApp", url=WA_LINK)],
        [InlineKeyboardButton("Call Us", callback_data="call")],
        [InlineKeyboardButton("About Us", callback_data="about")],
    ])

def kb_services():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("House Cleaning", callback_data="svc_house")],
        [InlineKeyboardButton("Office Cleaning", callback_data="svc_office")],
        [InlineKeyboardButton("Fumigation", callback_data="svc_fumigation")],
        [InlineKeyboardButton("Sofa / Carpet", callback_data="svc_sofa")],
        [InlineKeyboardButton("After Construction", callback_data="svc_construction")],
        [InlineKeyboardButton("Building Washing", callback_data="svc_building_wash")],
        [InlineKeyboardButton("Deep Toilet / Kitchen", callback_data="svc_deep")],
        [InlineKeyboardButton("Payment Details", callback_data="payment")],
        [InlineKeyboardButton("Book Now", callback_data="book")],
        [InlineKeyboardButton("Main Menu", callback_data="menu")],
    ])

def kb_book():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("House Cleaning", callback_data="book_house")],
        [InlineKeyboardButton("Office Cleaning", callback_data="book_office")],
        [InlineKeyboardButton("Fumigation", callback_data="book_fumigation")],
        [InlineKeyboardButton("Sofa / Carpet", callback_data="book_sofa")],
        [InlineKeyboardButton("After Construction", callback_data="book_construction")],
        [InlineKeyboardButton("Building Washing", callback_data="book_building_wash")],
        [InlineKeyboardButton("Deep Toilet / Kitchen", callback_data="book_deep")],
        [InlineKeyboardButton("Main Menu", callback_data="menu")],
    ])

def kb_back():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Payment Details", callback_data="payment")],
        [InlineKeyboardButton("Book Now", callback_data="book")],
        [InlineKeyboardButton("Main Menu", callback_data="menu")],
    ])

def kb_pay():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Copy Account Number", callback_data="copy_account")],
        [InlineKeyboardButton("I Have Sent My Receipt", callback_data="receipt_sent")],
        [InlineKeyboardButton("Book Now", callback_data="book")],
        [InlineKeyboardButton("Send Receipt on WhatsApp", url=WA_LINK)],
        [InlineKeyboardButton("Main Menu", callback_data="menu")],
    ])

def kb_sunday():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Call Us", callback_data="call")],
        [InlineKeyboardButton("Chat on WhatsApp", url=WA_LINK)],
        [InlineKeyboardButton("Pick Another Day", callback_data="book")],
        [InlineKeyboardButton("Main Menu", callback_data="menu")],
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
