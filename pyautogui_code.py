import pyautogui as p 



#انواع متد های کتابخانه puautogui

#برای اسکرین شات
p.screenshot()
#برای حرکت خود کار موس به مختصات مشخص
p.moveTo(111,999)
#برای کلیک کردن 
p.click()
#برای کلیک راست کردن 
p.rightClick()
#برای زدن یک دکمه از کی بورد 
p.press('j')
#برای نوشتن یک چیز به صورن خودکار
p.write('we are anonymous XD')
#نمایش هش رنگی یک پیکسل زا یک مختصات مشخص
x = p.pixel(15,16)
print(x)
#دو تا کلیک 
p.doubleClick()  
# دریافت موقعیت فعلی ماوس (x, y)
x = p.position()
print(x)
#ندازه مانیتور شما را نمایش می دهد 
x = p.size()
print(x)
#کلیک وسط 
p.middleClick(button='middle')
#حرکت به صورت کمی آرام از نقطه ای به نقطه ی دیگه خیلی باهاله 
p.dragTo(500, 500, duration=1)
# سه بار کلیک می کند 
p.tripleClick() 
# اسکرول را 10 درجه به بالا می برد
p.scroll(10) 
# اسکرول را 10 درجه به پایین می آورد
p.scroll(10) 
#این کد اسکرول افقی را را 10 درجه تکان می دهد 
p.hscroll(10)
# فشردن کلیک های ترکبی مثلا  shift + alt 
p.hotkey('ctrl', 'c')
# فشار دادن و نگه داشتن کلید
p.keyDown('ctrl')  
# رها کردن کلید
p.keyUp('ctrl') 
#عکس از تقطه خاصی از صفحه
s = p.screenshot(region=(0,0, 300, 400)) 
s.save('t.jpg')
