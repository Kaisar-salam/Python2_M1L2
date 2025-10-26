import telebot
from config import token

# создаем объект бота
bot = telebot.TeleBot(token)

# обработчик команды /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Я эхо-бот. Напиши что-нибудь — и я повторю!")

# обработчик всех текстовых сообщений
@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.send_message(message.chat.id, message.text)

# запуск бота
bot.infinity_polling()




from telebot.util import extract_arguments

bot = telebot.TeleBot(token)

# Создаем класс Car
class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def info(self):
        return f" Машина: {self.brand}, цвет: {self.color}"

# Хэндлер команды /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет! Используй команду /car цвет марка (например: /car красная Toyota)")

# Хэндлер команды /car
@bot.message_handler(commands=['car'])
def car_handler(message):
    args = extract_arguments(message.text).split()

    if len(args) < 2:
        bot.send_message(message.chat.id, "Пожалуйста, укажи цвет и марку. Пример: /car синяя BMW")
        return

    color = args[0]
    brand = " ".join(args[1:])
    car = Car(color, brand)

    bot.send_message(message.chat.id, car.info())

# Пример дополнительного хэндлера: команда /coin
from random import choice

@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(["ОРЕЛ", "РЕШКА"])
    bot.reply_to(message, coin)

# Запуск бота
bot.infinity_polling()
