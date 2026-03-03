from tkinter import *
from tkinter import messagebox

window = Tk()
window.geometry('400x400')
window.title('Tic-Tac-Toe')

c = Canvas(window, width=300, height=300)
l = Label(window, text='Press ENTER to reset the game')

answers = [''] * 9
counter = 0
game_over = False

def reset(event=None):
    global answers, counter, game_over
    answers = [''] * 9
    counter = 0
    game_over = False
    c.delete("all")
    draw_grid()

def draw_grid():
    c.create_line(100, 0, 100, 300)
    c.create_line(200, 0, 200, 300)
    c.create_line(0, 100, 300, 100)
    c.create_line(0, 200, 300, 200)

def check_win():
    win_positions = [
        (0,1,2), (3,4,5), (6,7,8),   
        (0,3,6), (1,4,7), (2,5,8),   
        (0,4,8), (2,4,6)             
    ]

    for a, b, c_ in win_positions:
        if answers[a] != '' and answers[a] == answers[b] == answers[c_]:
            return answers[a]   

    if '' not in answers:
        return "draw"

    return None

def draw_xo(pos_index, x, y):
    global answers, counter, game_over

    if game_over:
        return

    if answers[pos_index] != '':
        messagebox.showerror("Error", "Cell already taken!")
        return

    if counter % 2 == 0:
        symbol = 'o'
        c.create_oval(x - 30, y - 30, x + 30, y + 30, width=3)
    else:
        symbol = 'x'
        c.create_line(x - 30, y - 30, x + 30, y + 30, width=3)
        c.create_line(x - 30, y + 30, x + 30, y - 30, width=3)

    answers[pos_index] = symbol
    counter += 1

    result = check_win()
    if result == 'x':
        game_over = True
        messagebox.showinfo("Game Over", "X wins!")
    elif result == 'o':
        game_over = True
        messagebox.showinfo("Game Over", "O wins!")
    elif result == 'draw':
        game_over = True
        messagebox.showinfo("Game Over", "It's a draw!")

def click(event):
    if game_over:
        return

    x, y = event.x, event.y

    if not (0 <= x <= 300 and 0 <= y <= 300):
        return

    col = x // 100
    row = y // 100
    index = row * 3 + col

    center_x = col * 100 + 50
    center_y = row * 100 + 50

    draw_xo(index, center_x, center_y)


c.bind("<Button-1>", click)
window.bind("<Return>", reset)

c.pack(pady=10)
l.pack()

draw_grid()
window.mainloop()
