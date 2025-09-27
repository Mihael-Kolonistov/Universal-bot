import qrcode
import os
import cv2
from aiogram import executor, types, Dispatcher, Bot
from pyzbar.pyzbar import decode
TOKEN = "8488927434:AAG8Izo0Tf3EMnRqPYIHgHKJvP9hCP0RzcY"

bot = Bot(token=TOKEN, parse_mode='HTML')
dp = Dispatcher(bot=bot)


@dp.message_handler(commands=['start','help'])
async def start(message: types.Message):
    await message.reply(f'''Привет! 
Этот бот может делать QR-коды, считать, делать картинки симфолами из фото(acsil) и многое другое!
                        
/help - Это меню, перезапуск
/acsil - Из фото текст
/math  - Калькулятор
/qr    - Генерировать  QR-код
/deqr  - Расшифровать QR-код  
/info  - Информация, полезные материалы 
''', parse_mode='html')   

  
@dp.message_handler(commands=['acsil'])
async def start(message: types.Message):
        await message.reply(f'ACSIL-генератор активен!\nПришли фото (ВАЖНО: КАК ФАЙЛ), а я сделаю ACSIL-арт', parse_mode='html')  
        @dp.message_handler(content_types=['document'])
        async def acsil_aio(message: types.Message):
            global old_f
            try:
                 os.remove(f"{destination}")
            except:
                 print("no old files")            
            destination = f"{message.from_user.id}.jpg"
            await message.reply(f'Качаю...', parse_mode='html')
            destination_file = await message.document.download(destination)
            string = " `.,-':<>;+!*/?%&98#"
            coef = 255 / (len(string) - 1)
            image = cv2.imread(destination)
            height, width, channels = image.shape
            gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            await message.reply(f'Обработка...', parse_mode='html')
            with open(f"{destination}.txt", "w") as file:
                global old_f
                for x in range(0, width - 1, 8):
                    s = ""
                    for y in range(0, height - 1, 4):
                        try:
                            s += string[len(string) - int(gray_image[x, y] / coef) - 1]
                            continue
                        except IndexError:
                            pass
                    if len(s) != 0:
                        file.write(s + "\n")
                old_f = destination                
            await message.reply(f'Отправка...', parse_mode='html')
            l=open(f"{destination}.txt", 'rb')
            await message.reply_document(l)
            l.close()
            os.remove(f"{destination}.txt")
@dp.message_handler(commands=['qr'])
async def start(message: types.Message):
        await message.reply(f'QR-генератор активен!\nПришли URL, а я сделаю QR-code', parse_mode='html')  
        @dp.message_handler()  
        async def qr_aio(message: types.Message):
            wifi_string = f"{message.text}"
            await message.reply(f'Проверка...', parse_mode='html')
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(wifi_string)
            qr.make(fit=True)
            await message.reply(f'Генерация...', parse_mode='html')
            img = qr.make_image(fill='black', back_color='white')
            img.save(f"{message.from_user.id}.jpg")
            await message.reply(f'Отправка...', parse_mode='html')
            l=open(f"{message.from_user.id}.jpg", 'rb')
            await message.reply_document(l)
            l.close()
            os.remove(f"{message.from_user.id}.jpg")
@dp.message_handler(commands=['math'])
async def start(message: types.Message):
        await message.reply(f'Пришли пример.\nЗнаки:\n ":" будет "/"\n"x" будет "*"\n"степень" будет "основание**показатель"\n\nДля извлечения квадратного корня возводите в степень 0.5\nНе используйте "="', parse_mode='html')
        @dp.message_handler()
        async def primer_aio(message: types.Message):          
            try:
                await message.reply(f'Ответ: <code>{eval(message.text)}</code>. Нажми, чтобы скопировать!', parse_mode='html')
            except:
                await message.reply(f'Ошибка при счете примера. Проверьте правильнсть записи!', parse_mode='html') 

@dp.message_handler(commands=['info'])
async def inform(message: types.Message):
        await message.reply(f'*this command is empty*')
        
    
@dp.message_handler(commands=['deqr'])
async def start(message: types.Message):
        await message.reply(f'Пришли QR-код (ВАЖНО: КАК ФАЙЛ), а я пришлю ссылку', parse_mode='html')  
        @dp.message_handler(content_types=['document'])
        async def acsil_aio(message: types.Message):
            global old_f
            try:
                 os.remove(f"{old_f}")
            except:
                 print("no old files")            
            destination = f"{message.from_user.id}-qr.jpg"
            await message.reply(f'Качаю...', parse_mode='html')
            destination_file = await message.document.download(destination)
            await message.reply(f'Обработка...', parse_mode='html')
            old_f = destination            
            try:
                img = cv2.imread(destination)
                decoded_data = decode(img)
                url = decoded_data[0].data.decode()              
                await message.reply(f'Ваша ссылка: <code>{url}</code>', parse_mode='html')
            except:
                await message.reply(f'Невозможно расшифровать', parse_mode='html')
               
if __name__ == "__main__":
    executor.start_polling(dispatcher=dp)

