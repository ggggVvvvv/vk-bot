from vk_api.keyboard import VkKeyboard, VkKeyboardColor

def get_keyboard():
    keyboard = VkKeyboard(one_time=False)
    keyboard.add_button("Привет", color=VkKeyboardColor.PRIMARY)
    keyboard.add_button("Помощь", color=VkKeyboardColor.SECONDARY)
    keyboard.add_line()
    keyboard.add_button("Пока", color=VkKeyboardColor.NEGATIVE)
    keyboard.add_button("/info", color=VkKeyboardColor.POSITIVE)
    return keyboard.get_keyboard()