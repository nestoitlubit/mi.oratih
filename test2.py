import telebot
from telebot import types

bot = telebot.TeleBot('8217913824:AAGWPj7IBxJNuF4p53z3NFAT4yx_BVoahwU')


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("👋 Поздороваться")
    btn2 = types.KeyboardButton("Задать вопрос❓")
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id,
                     text="Привет, {0.first_name}! Я помощник Менторов по Python".format(message.from_user),
                     reply_markup=markup)


@bot.message_handler(content_types=['text'])
def func(message):
    if (message.text == "👋 Поздороваться"):
        bot.send_message(message.chat.id, text="Привеет.. За помощью ко мне это правильное решение!)")

    elif (message.text == "Задать вопрос❓"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn1 = types.KeyboardButton("Кто мой создатель ?")
        btn2 = types.KeyboardButton("Что я могу?")
        back = types.KeyboardButton("Вернуться в главное меню")
        markup.add(btn1, btn2, back)
        bot.send_message(message.chat.id, text="Выбирай вопрос", reply_markup=markup)

    elif (message.text == "Кто мой создатель ?"):
        bot.send_message(message.chat.id,
                         "Мой создатель\nимя: Аскат Кулманов\nдолжность: Ментор+(Разработчик по PYTHON)\nсоц сети:\ninstagram:--> @askochiik\ntelegram: --> @askochiik")

    elif message.text == "Что я могу?":
        bot.send_message(message.chat.id, text="Я могу показать 3х месячную программу по изучению (PYTHON)")
        murkup_inline = types.InlineKeyboardMarkup()
        item_yes = types.InlineKeyboardButton(text='Показать', callback_data='yes')
        item_no = types.InlineKeyboardButton(text='Отменить', callback_data='no')
        murkup_inline.row(item_yes, item_no)
        bot.send_message(message.chat.id, text="Показать вам список курса?", reply_markup=murkup_inline)

    elif (message.text == "Вернуться в главное меню"):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        button1 = types.KeyboardButton("👋 Поздороваться")
        button2 = types.KeyboardButton("Задать вопрос❓")
        markup.add(button1, button2)
        bot.send_message(message.chat.id, text="Вы вернулись в главное меню", reply_markup=markup)
    else:
        bot.send_message(message.chat.id, text="На такую команду я не отвечаю прости..\n Мой создатель будет ругать)")




@bot.callback_query_handler(func=lambda call: call.data in ['yes', 'no'])
def callback_inline(call):
    if call.data == 'yes':
        markup_inline = types.InlineKeyboardMarkup()
        month1 = types.InlineKeyboardButton('1 месяц', callback_data='month1')
        month2 = types.InlineKeyboardButton('2 месяц', callback_data='month2')
        month3 = types.InlineKeyboardButton('3 месяц', callback_data='month3')
        markup_inline.row(month1, month2, month3)
        bot.send_message(call.message.chat.id, 'Выбирай из ряда свой месяц', reply_markup=markup_inline)
    elif call.data == 'no':
        bot.send_message(call.message.chat.id, 'Хорошо, не буду показывать список курса.')


@bot.callback_query_handler(func=lambda call: call.data.startswith('month'))
def handle_month_callback(call):
    month = call.data[-1]
    markup_inline = types.InlineKeyboardMarkup()


    buttons = [types.InlineKeyboardButton(f'День {i+1}', callback_data=f'm{month}_day{i+1}') for i in range(30)]


    for i in range(0, 30, 5):
        markup_inline.row(*buttons[i:i+5])

    bot.send_message(call.message.chat.id, f'Вы выбрали {month}-й месяц! Вот 30-дневная программа:',
                     reply_markup=markup_inline)


@bot.callback_query_handler(func=lambda call: call.data.startswith('month'))
def handle_month_callback(call):
    month = call.data[-1]
    markup_inline = types.InlineKeyboardMarkup()

    buttons = [types.InlineKeyboardButton(f'День {i}', callback_data=f'm{month}_day{i}') for i in range(1, 31)]
    for i in range(0, 30, 5):
        markup_inline.row(*buttons[i:i+5])

    bot.send_message(call.message.chat.id, f'Вы выбрали {month}-й месяц! Вот 30-дневная программа:',
                     reply_markup=markup_inline)


@bot.callback_query_handler(func=lambda call: call.data.startswith('m'))
def handle_day_callback(call):
    bot.send_message(call.message.chat.id, f"Вы выбрали {call.data}! Текст позже можно будет добавить сюда.")


bot.polling(none_stop=True)