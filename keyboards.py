from pyrogram.types import KeyboardButton, InlineKeyboardButton,InlineKeyboardMarkup
from pyrogram.types import ReplyKeyboardMarkup,InlineKeyboardMarkup
from pyrogram import emoji


btn_info = KeyboardButton(f'{emoji.INFORMATION}Инфо')
btn_games = KeyboardButton(f'{emoji.VIDEO_GAME}Игры')
btn_profile = KeyboardButton(f'{emoji.PERSON}Профиль')

btn_rps = KeyboardButton(f'{emoji.PLAY_BUTTON}Камень,ножницы,бумага')
btn_quest = KeyboardButton(f'{emoji.CITYSCAPE_AT_DUSK}Квест')
btn_back = btn_profile = KeyboardButton(f'{emoji.BACK_ARROW}Назад')
btn_math = KeyboardButton(f'{emoji.BRAIN}Задачи')

btn_rock = KeyboardButton(f'{emoji.ROCK}Камень')
btn_scissors = KeyboardButton(f'{emoji.SCISSORS}Ножницы')
btn_paper = KeyboardButton(f'{emoji.NOTEBOOK}Бумага')

kb_rps = ReplyKeyboardMarkup(
    keyboard=[
        [btn_rock,btn_paper,btn_scissors],
        [btn_back]
    ],
resize_keyboard=True
)
btn_image = KeyboardButton(f'{emoji.FRAMED_PICTURE}Сгенерировать изображение')
kb_main=ReplyKeyboardMarkup(
    keyboard=[
        [btn_info,btn_games,btn_profile,btn_image]
    ],
    resize_keyboard = True
)
kb_games =  ReplyKeyboardMarkup(
    keyboard=[
            [btn_rps],
            [btn_quest,btn_math, btn_back]
        ],
        resize_keyboard=True
)
inline_kb_start_quest=InlineKeyboardMarkup([
    [InlineKeyboardButton('Пройти квест',
                          callback_data = 'start_quest')]
])
inline_kb_choice_door=InlineKeyboardMarkup([
    [InlineKeyboardButton('🔴🚪красная дверь',callback_data='red_door')],
    [InlineKeyboardButton('🟤🚪коричневая дверь',callback_data='brown_door')]
])
inline_kb_red_door=InlineKeyboardMarkup([
    [InlineKeyboardButton('🥛выпить молоко',callback_data='milk')],
    [InlineKeyboardButton('🚶‍♂️идти дальше',callback_data='move_on')]

])
inline_kb_brown_door=InlineKeyboardMarkup([
    [InlineKeyboardButton('🏺забрать вазу',callback_data='take_vase')],
    [InlineKeyboardButton('🚪открыть дверь',callback_data='open_door')],
    [InlineKeyboardButton('👀осмотрется', callback_data='look_around')]
])

inline_kb_start_math=InlineKeyboardMarkup([
    [InlineKeyboardButton('Пройти задачи!',
                          callback_data='start_math')]
])
inline_kb_choice_math=InlineKeyboardMarkup([
    [InlineKeyboardButton('¹⁾задача',callback_data='first_math')],
    [InlineKeyboardButton('²⁾задача',callback_data='second_math')],
    [InlineKeyboardButton('³⁾задача',callback_data='third_math')]
])
inline_kb_choice_first_task=InlineKeyboardMarkup([
    [InlineKeyboardButton('40',callback_data='first_answer_1')],
    [InlineKeyboardButton('42',callback_data='second_answer_1')],
    [InlineKeyboardButton('44',callback_data='third_answer_1')],
    [InlineKeyboardButton('46',callback_data='fourth_answer_1')]
])
inline_kb_choice_second_task=InlineKeyboardMarkup([
    [InlineKeyboardButton('7',callback_data='first_answer_2')],
    [InlineKeyboardButton('17',callback_data='second_answer_2')],
    [InlineKeyboardButton('60',callback_data='third_answer_2')],
    [InlineKeyboardButton('-7',callback_data='fourth_answer_2')]
])
inline_kb_choice_third_task=InlineKeyboardMarkup([
    [InlineKeyboardButton('14',callback_data='first_answer_3')],
    [InlineKeyboardButton('17',callback_data='second_answer_3')],
    [InlineKeyboardButton('21',callback_data='third_answer_3')],
    [InlineKeyboardButton('25',callback_data='fought_answer_3')],
])

