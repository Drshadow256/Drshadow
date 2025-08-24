import pyautogui as p
import time

# تنظیمات
p.PAUSE = 0.1
p.FAILSAFE = True

# گرفتن اطلاعات صفحه
screen_width, screen_height = p.size()
print(f"اندازه صفحه: {screen_width}x{screen_height}")

# حرکت ماوس به مرکز صفحه
p.moveTo(screen_width/2, screen_height/2)

# کلیک راست
p.click(button='right')

# بازگشت به موقعیت اولیه
p.moveTo(100, 100)

# تایپ در نوت‌پد
p.write('Hello PyAutoGUI!', interval=0.05)
p.press('enter')

# گرفتن اسکرین شات
p.screenshot('my_screenshot.png')

# پیدا کردن تصویر روی صفحه
try:
    location = p.locateOnScreen('button.png')
    if location:
        p.click(p.center(location))
except:
    print("تصویر پیدا نشد")
