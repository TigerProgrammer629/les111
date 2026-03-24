import telebot
from confice import token
from logic_ai import get_class

bot = telebot.TeleBot(token)

@bot.message_handler(content_types=['photo']) # Бот будет реагировать, когда ему отправляют картинку
def send_class(message): 

    file_info = bot.get_file(message.photo[-1].file_id) # Получаем информацию о картинке

    file_name = file_info.file_path.split('/')[-1] # Получаем имя картинки

    downloaded_file = bot.download_file(file_info.file_path) # Скачиваем картику в файл

    with open(file_name, 'wb') as new_file: # Создаем новый файл
 
        new_file.write(downloaded_file) # Сохраняем в файл картинку

    result = get_class(file_name)

    bot.reply_to(message, result)

bot.infinity_polling()