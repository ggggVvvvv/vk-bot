#=================== ИМПОРТ МОДУЛЕЙ ==================================#
from config import TOKEN, ADMIN
ADMIN = int(ADMIN)
import vk_api
from vk_api.longpoll import VkLongPoll, VkEventType

#импорт своих модулей
from keyboards import get_keyboard
from utils import save_user, load_user, save_quiz_data


import random
import time


#Подключаемся к ВК и создаём активную сессию
vk_session = vk_api.VkApi(token=TOKEN)
vk = vk_session.get_api()

#Запускаем лонгполинг, чтобы бот мог получить информацию сервера
longpoll = VkLongPoll(vk_session)

#создали отдельную функцию для отправки сообщений (*Оптимизация*)
def send_message(user_id, message, keyboard=None):
    vk.messages.send(user_id=user_id,
                     message = message,
                     keyboard = keyboard,
                     random_id=0
                     )




def send_all(message):
    users = load_user()
    cnt = 0
    for user in users:
        cnt += 1
        send_message(user, message)
        #Пауза в рассылке
        if cnt > 10:
            time.sleep(0.5)
            cnt = 0


print("Бот запущен")
user_states = {}
user_data = {}
#Мы ждём совершения события
for event in longpoll.listen():

    #Если получили новое сообщение
    if event.type == VkEventType.MESSAGE_NEW and event.to_me:

        #узнаем кто написал
        user_id = event.user_id
        #получаем текст сообщения и делаем его маленьким
        text = event.text.lower()
        status = save_user(user_id)

        #Если пользователь новый
        if status:
            send_message(user_id, "Привет, новый пользователь :) Будем знакомы!")

        if text[0] == "/":
            #это команды обрабатываемые здесь
            if text == "/start":
                send_message(user_id,"Привет я бот, напиши '/help' для или '/?' для справки")
                send_message(user_id, "Выбери кнопку", get_keyboard())
            elif text == "/help" or text == "/?":
                send_message(user_id,"/start - начать бота\n/help или /? - справка\n/info - информация о боте")
            elif text == "/info":
                send_message(user_id, "Я бот-учитель Егора Васильева помогаю кодить.")
            elif text == "/quiz":
                user_states[user_id] = "name" #ожидаем имя
                send_message(user_id, "Как тебя зовут?")
            elif text == "/users":
                send_message(user_id, f"Кол-во пользователей {len(load_user())}", get_keyboard())
            elif text == "/send":
                if user_id == ADMIN:
                    send_all("Массовая рассылка")
                else:
                    send_message(user_id, "Sudo: Permission denied")
            else:
                send_message(user_id,"Тебе что-то нужно? Я не понял тебя")
        else:
            #блок для обработки текста
            if "привет" in text:
                hi_ans = ["Привет я рад тебя видеть", "Привет", "Здравствуйте", "Hello", "Hola"]
                send_message(user_id, random.choice(hi_ans))
            elif "пока" in text:
                bye_ans = ["Пока пока!", "bye", "¡adiós!", "До свидания", "пока. Надеюсь ты ещё придёшь"]
                send_message(user_id,random.choice(bye_ans))
            elif "помощь" in text:
                send_message(user_id, "/start - начать бота\n/help или /? - справка\n/info - информация о боте")
            elif user_states.get(user_id) == "name":
                name = text
                #Создаём словарик внутри словарика
                user_data[user_id] = {}
                user_data[user_id]["name"] = name

                send_message(user_id, f'Рад знакомству, {name}')
                user_states[user_id] = "age"
                send_message(user_id, f'Хорошо, сколько тебе лет?')

            elif user_states.get(user_id) == "age":
                age = text
                user_data[user_id]["age"] = age
                send_message(user_id, f'Хорошо, я запомнил тебе {age} лет')
                user_states[user_id] = "color"
                send_message(user_id, "Какой твой любимый цвет?")

            elif user_states.get(user_id) == "color":
                color = text
                user_data[user_id]["color"] = color
                send_message(user_id, f'Хорошо, твой любимый цвет: {color}')
                user_states[user_id] = "done"
                print(user_data)
                save_quiz_data(user_id, user_data[user_id])
                send_message(user_id, "Спасибо за ответы")
            else:
                other_ans = ["Я не понял", "что?", "?", "Я потерял нить диалога...", "Извини. Я потерялся"]
                send_message(user_id, "Я не понимаю")
        print(f'message.text({text})')
