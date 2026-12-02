import telebot
from dotenv import load_dotenv
import os
from utils import *
load_dotenv()
my_tg_token = os.getenv("TOKEN")
bot = telebot.TeleBot(my_tg_token)

print("Бот запущено!!")


@bot.message_handler(commands=["start"])
def start_message(message):
    bot.send_message(message.chat.id, "Бот запущено!")
    print(message.from_user)


@bot.message_handler(commands=["coin"])
def coin_message(message):
    bot.send_message(message.chat.id, f"монетку підкинуто {flipcoin()}")
    print(message.from_user)


@bot.message_handler(commands=["dice"])
def dice_message(message):
    bot.send_message(message.chat.id, f"на кубіку {roll_dice()}")
    print(message.from_user)


@bot.message_handler(commands=["password"])
def passwort_message(message):
    bot.send_message(message.chat.id,
                     f"ваш новий пароль {generate_password()}")
    print(message.from_user)


@bot.message_handler(commands=["wish"])
def wish_message(message):
    bot.send_message(message.chat.id, f"ваше побажаняя {generate_wish()}")
    print(message.from_user)


@bot.message_handler(commands=["joke"])
def joke_message(message):
    bot.send_message(message.chat.id, generate_joke())
    print(message.from_user)


@bot.message_handler(commands=["quote"])
def quote_message(message):
    bot.send_message(message.chat.id, generate_quote())
    print(message.from_user)


@bot.message_handler(commands=["future"])
def future_message(message):
    bot.send_message(message.chat.id, predict_future())
    print(message.from_user)


@bot.message_handler(commands=["challenge"])
def challenge_message(message):
    bot.send_message(message.chat.id, f"ваша ціль {daily_challenge()}")
    print(message.from_user)


@bot.message_handler(commands=["compliment"])
def compliment_message(message):
    bot.send_message(message.chat.id, generate_compliment())
    print(message.from_user)


bot.infinity_polling()