from tkinter import *
import random
from tkinter import messagebox
import time


# Настройки окна
window = Tk()
window.geometry("400x300")
window.title("Schulte")
window['bg'] = 'white'
window.resizable(False, False)


# Виджеты
def restart():
    if messagebox.askyesno('Готовы?','После нажатия Да будет отсчитываться время...'):
        global random_numbers, game_frame, numbers_in_order,start_time
        greeting_frame.forget()
        numbers_in_order = [i for i in range(1, 10)]
        random_numbers = [i for i in range(1, 10)]
        random.shuffle(random_numbers)
        game_frame = Frame()
        game_frame.pack(expand=True)
        start_time = time.time()
        row = 0
        column = 0


    for number in random_numbers:
        button = Button(game_frame, text=number, font=('Arial', 15, 'bold'), width=8, height=3)
        button.grid(row=row, column=column)
        button.bind('<Button-1>', click)
        column += 1
        if column == 3:
            row += 1
            column = 0


def click(event):
    # print(event.widget)
    if numbers_in_order[0] == event.widget['text']:
        numbers_in_order.pop(0)
        # Дизейбл кнопки и анбайнд
        event.widget.unbind('<Button-1>')
        event.widget['state'] = 'disabled'
        event.widget['bg'] = 'green'
    else:
        messagebox.showerror('Ой', 'Вы ошиблись! Начинаем заново.')
        game_frame.destroy()
        restart()


    if len(numbers_in_order) == 0:
        end_time = time.time()
        total_time = round(end_time - start_time,3)
        messagebox.showinfo('Поздравляем!', f'Вы победили!\nВаше время: {total_time} c')
        game_frame.destroy()
        greeting_frame.pack(expand=True)


greeting_frame = Frame(bg='white')
greeting_frame.pack(expand=True)


text1 = 'Шульте — это простая игра, которая развивает\nпериферическое зрение, скорость чтения и реакцию!\n'
text2 = 'Правила игры:\n1. Игрок должен быстрее всех выбрать все числа\nпо порядку от 1 до 9.\n2. Если игрок ошибается – игра начинается заново.\n'
text3 = '3. Побеждает тот, кто быстрее всех справится с задачей.'


Label(greeting_frame, text=text1+text2+text3, justify=LEFT, font=('Arial', 10), bg='white').pack(padx=10, pady=20)
Button(greeting_frame, width=15, text='Начать игру', command=restart).pack(padx=10, pady=20)




# Перезапуск игры
def start(event):
    if messagebox.askyesno('Вопрос', 'Вы уверены, что хотите прервать игру?'):
        game_frame.destroy()
        greeting_frame.pack(expand=True)


window.bind('<Escape>', start)


# Конец программы
window.mainloop()
