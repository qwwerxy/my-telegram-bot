
import config
import telebot
from random import choice

bot = telebot.TeleBot(config.token)

class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def info(self):
        return f"Марка: {self.brand}\nЦвет: {self.color}"


@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(["ОРЁЛ", "РЕШКА"])
    bot.reply_to(message, coin)


@bot.message_handler(commands=['car'])
def car_handler(message):
    args = telebot.util.extract_arguments(message.text)
    car_data = args.split(maxsplit=1)

    if len(car_data) < 2:
        bot.reply_to(message, "Напиши: /car цвет марка")
        return

    car = Car(car_data[0], car_data[1])
    bot.reply_to(message, car.info())


bot.infinity_polling()

