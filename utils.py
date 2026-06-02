import json

#Функция для сохранения пользователя
def save_user(user_id):
    try:
        with open('users.json', 'r') as f:
            users = json.load(f)
    except:
        # если ошибка
        users = []

    # если пользователя нет то добавляем в список
    if user_id not in users:
        users.append(user_id)
        #сохраняем список пользователей
        with open('users.json', 'w') as f:
            json.dump(users, f)
        #сообщаем что пользователь новые
        return True
    #сообщаем что пользователь старый
    return False
#функция загрузки пользователей
def load_user():
    try:
        with open('users.json', 'r') as f:
            return json.load(f)
    except:
        # если ошибка
        return []

def save_quiz_data(user_id, data):
    try:
        with open("quiz_data.json", "r", encoding="utf-8") as f:
            quiz_data = json.load(f)
    except:
        #Если файла нет
        quiz_data = {}

    quiz_data[user_id] = data
    with open("quiz_data.json", "w", encoding="utf-8") as f:
        json.dump(
            quiz_data,
            f,
            ensure_ascii=False,
        )
