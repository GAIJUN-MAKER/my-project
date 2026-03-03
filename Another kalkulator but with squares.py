from tkinter import*
from tkinter import messagebox
import math
window = Tk()
window.geometry('300x250')
window.title('Решатель уравнений')

def equate(event):
    try:
        a = entry_a.get()
        b = entry_b.get()
        c = entry_c.get()
        a = int(a)
        b = int(b)
        c = int(c)
        messagebox1 = messagebox.askyesno('Проверка','Вы уверены, что хотите решить это уравнение со значениями ' + str(a) + ', ' + str(b) + ' и ' +str(c) + ' ? ')
        if not messagebox1:
            return
        D = b**2 - 4*a*c
        output.delete(1.0,END)
        if D >= 0:
            x1 = (-b + math.sqrt(D))/ (2*a)
            x2 = (-b - math.sqrt(D))/ (2*a)
            r = 'Дискриминант равен ' + str(D)+ '\nx1 = ' + str(x1) + '\nx2 = ' + str(x2) + ' '
        else:
            r = 'Дискриминант равен ' + str(D) + '\nУравнение не имеет решений'
        output.insert(END, r)
    except ValueError:
        output.delete(1.0,END)
        output.insert(END,'Убедитесь, что ввели 3 числа.')



def click(event):
    info1 = f'Координаты: x = {event.x}, y = {event.y}\n'
    info2 = f'Виджет: {event.widget}\n'
    messagebox.showinfo('Что хранится в event?', info1 + info2)


def press(event):
    info1 = f'Введите число a'
    messagebox.showinfo('Информация',info1)


def clear(event):
    event.widget.focus()
    event.widget.delete(0,END)
    
    
   
        
    



labelframe1 = LabelFrame(text = 'Введите исходные данные',width = 20,height = 90)
entry_a = Entry(labelframe1,width = 3)
label1 = Label(labelframe1,text = 'x**2+')
entry_b = Entry(labelframe1,width = 3)
label2 = Label(labelframe1,text = 'x+')
entry_c = Entry(labelframe1,width = 3)
label3 = Label(labelframe1,text = '= 0')
labelframe2 = LabelFrame(text = 'Решение')
output = Text(labelframe2,height =5)
labelframe1.pack(pady =10)
entry_a.pack(side = LEFT)
label1.pack(side = LEFT)
entry_b.pack(side = LEFT)
label2.pack(side = LEFT)
entry_c.pack(side = LEFT)
label3.pack(side = LEFT)
labelframe2.pack(pady = 10)
output.pack(pady = 10, padx = 10)
window.bind('<Double-Button-1>', click)
window.bind('0',press)
window.bind('<Return>',equate)
entry_a.bind('<FocusIn>',clear)
entry_b.bind('<FocusIn>',clear)
entry_c.bind('<FocusIn>',clear)
window.bind('<Control-Key-1>',lambda event: entry_a.focus())
window.bind('<Control-Key-2>',lambda event: entry_b.focus())
window.bind('<Control-Key-3>',lambda event: entry_c.focus())
