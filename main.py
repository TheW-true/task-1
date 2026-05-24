import datetime
from errno import EUSERS
from idlelib.rpc import response_queue
import base64
import requests
from pyrogram import Client,filters
import  config
import keyboards
import random
import json
from FusionBrain_AI import generate
from pyrogram import (Client,filters)
from pyrogram.types import ForceReply

bot = Client(
    api_id = config.API_ID,
    api_hash = config.API_HASH,
    bot_token = config.BOT_TOKEN,
    name = 'bot_bots'
)
response = requests.get('https://api.github.com')

def button_filter(button):
   async def func(_, __, msg):
       return msg.text == button.text
   return filters.create(func, "ButtonFilter", button=button)


@bot.on_message(filters.command("start"))
async def start(bot,message):
    await message.reply ('Добро пожаловать!',reply_markup=keyboards.kb_main)
    await bot.send_sticker(message.chat.id,'CAACAgUAAxkBAAEOtAZoTtAhSotF1FgDmB_K4CUHm8cfzgACbwMAAukKyAOvzr7ZArpddDYE')
    with open('users.json','r')as file:
        users = json.load(file)
        if str(message.from_user.id) not in users.keys():
            users[message.from_user.id] = 100
            with open('users.json','w')as file:
                json.dump(users, file)
@bot.on_message(filters.command("info")| button_filter(keyboards.btn_info))
async def info(bot,message):
    await message.reply ('Тут описание моих возможностей:')

@bot.on_message(filters.command("time"))
async def time(bot,message):
    await message.reply (f"Текущее время и дата:{datetime.datetime()}")

@bot.on_message(filters.command("games")| button_filter(keyboards.btn_games))
async def games(bot,message):
    await message.reply("Выбери игру", reply_markup=keyboards.kb_games)

@bot.on_message(filters.command("back")| button_filter(keyboards.btn_back))
async def back(bot,message):
    await message.reply("Вернутся назад", reply_markup=keyboards.kb_main)
@bot.on_message(
    button_filter(keyboards.btn_rock) |
    button_filter(keyboards.btn_scissors) |
    button_filter(keyboards.btn_paper)
)

@bot.on_message(filters.command("game") | button_filter(keyboards.btn_rps))
async def game(bot, message):
        with open('users.json', 'r') as file:
            users = json.load(file)
        await message.reply("Твой ход", reply_markup=keyboards.kb_rps)
        if users[str(message.from_user.id)] >= 10:
            rock = keyboards.btn_rock.text
            scissors = keyboards.btn_scissors.text
            paper = keyboards.btn_paper.text
            user = message.text
            pc = random.choice([rock, scissors, paper])

            if user == pc:
                await message.reply("Ничья")
            elif (user == rock and pc == scissors) or (user == scissors and pc == paper) or (
                    user == paper and pc == rock):
                await message.reply(f"Ты выиграл. Бот выбрал {pc}", reply_markup=keyboards.kb_games)
                users[str(message.from_user.id)] += 10
            else:
                await message.reply(f"Ты проиграл. Бот выбрал {pc}", reply_markup=keyboards.kb_games)
                users[str(message.from_user.id)] -= 10
                with open("users.json", "w") as file:
                    json.dump(users, file)
        else:
            await message.reply(
                f'Не хватает средств.На твоём счету {users[str(message.from_user.id)]} Минимальная суммадля игры - 10')

@bot.on_message(filters.command("quest") | button_filter(keyboards.btn_quest))
async def quest(bot, message):
    await message.reply_text('Хотите ли вы отправится в увлекательное путешествие полное приключений и загадок?',
    reply_markup=keyboards.inline_kb_start_quest)


query_text = 'Введите запрос для генерации изображения'

@bot.on_message(button_filter(keyboards.btn_image))
async def image_command(bot, message):
    await message.reply(query_text)

@bot.on_message(filters.reply)
async def reply(bot, message):
        if message.reply_to_message.text == query_text:
            query = message.text
            await message.reply_text(f"Генерирую изображение по запросу **{query}**\n"
                                     f"Ожидание около минуты")

            images = await generate(query)
            if images:
                image_data = base64.b64decode(images[0])
                img_num = random.randint(1, 99)
                with open(f"images/image{img_num}.jpg", "wb") as file:
                    file.write(image_data)
                await bot.send_photo(message.chat.id, f'images/image{img_num}.jpg',
                                     reply_to_message_id=message.id,
                                     reply_markup=keyboards.kb_main)

            else:
                await message.reply_text("Возникла ошибка, попробуйте еще раз",
                                         reply_to_message_id=message.id,
                                         reply_markup=keyboards.kb_main)

@bot.on_message(filters.command("math") | button_filter(keyboards.btn_math))
async def math(bot, message):
    await message.reply_text('Хочешь войти мир чисел и уровнений?',
    reply_markup=keyboards.inline_kb_start_math)

@bot.on_callback_query()
async def handle_query(bot,query):
    await query.message.delete()
    if query.data == 'start_math':
        await query.message.reply_text('У тебя на выбор всего 3 задачи,Выбери одну из них!',
                                       reply_markup=keyboards.inline_kb_choice_math)

    elif query.data =='first_math':
        await query.message.reply_text(
            "Задача 1:Вычислите значение выражения: (15 + 7) * 2 - 10 / 5",
            reply_markup=keyboards.inline_kb_choice_first_task)

    elif query.data =='second_math':
        await query.message.reply_text(
            "Задача 2:Решите уравнение: x + 5 = 12",
            reply_markup=keyboards.inline_kb_choice_second_task
        )
    elif query.data == 'third_math':
        await query.message.reply_text(
            "Задача 3:Какое из чисел делится на 3 без остатка?",
            reply_markup=keyboards.inline_kb_choice_third_task
        )
    elif query.data == 'first_answer_1':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
    elif query.data == 'second_answer_1':
        await bot.answer_callback_query(
            query.id,
            text="Ответ верный, молодец!",
            show_alert=True
        )
    elif query.data == 'third_answer_1':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
    elif query.data == 'fourth_answer_1':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
    elif query.data == 'first_answer_2':
        await bot.answer_callback_query(
            query.id,
            text="Ответ верный, молодец!",
            show_alert=True
        )
    elif query.data == 'second_answer_2':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
    elif query.data == 'third_answer_2':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
    elif query.data == 'fourth_answer_2':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
    elif query.data == 'first_answer_3':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
    elif query.data == 'second_answer_3':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
    elif query.data == 'third_answer_3':
        await bot.answer_callback_query(
            query.id,
            text="Ответ верный, молодец!",
            show_alert=True
        )
    elif query.data == 'fought_answer_3':
        await bot.answer_callback_query(
            query.id,
            text="Ответ не верный, попробуй ещё раз.",
            show_alert=True
        )
bot.run()






