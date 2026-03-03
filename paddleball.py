from tkinter import *
import random
import time

class Ball:
    def __init__(self, canvas, paddle, color, scoreboard):
        self.canvas = canvas
        self.paddle = paddle
        self.scoreboard = scoreboard
        self.id = canvas.create_oval(10, 10, 25, 25, fill=color)
        self.canvas.move(self.id, 245, 100)
        starts = [-3, -2, -1, 1, 2, 3]
        random.shuffle(starts)
        self.x = starts[0]
        self.y = -3
        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width = self.canvas.winfo_width()
        self.hit_bottom = False
        self.speed_multiplier = 1
        self.start_time = time.time()

    def draw(self):
        self.canvas.move(self.id, self.x * self.speed_multiplier, self.y * self.speed_multiplier)
        pos = self.canvas.coords(self.id)
        if pos[1] <= 0:
            self.y = 3
        if pos[3] >= self.canvas_height:
            self.hit_bottom = True
        if self.hit_paddle(pos):
            self.y = -3
            self.scoreboard.increase_score()
        if pos[0] <= 0:
            self.x = 3
        if pos[2] >= self.canvas_width:
            self.x = -3


        if time.time() - self.start_time >= 5:
            self.speed_multiplier += 0.2
            self.start_time = time.time()

    def hit_paddle(self, pos):
        paddle_pos = self.canvas.coords(self.paddle.id)
        if (pos[2] >= paddle_pos[0] and pos[0] <= paddle_pos[2]) and \
           (pos[3] >= paddle_pos[1] and pos[3] <= paddle_pos[3]):
            return True
        return False


class Paddle:
    def __init__(self, canvas, color):
        self.canvas = canvas
        self.id = canvas.create_rectangle(0, 0, 100, 10, fill=color)
        self.canvas.move(self.id, 200, 300)
        self.x = 0
        self.canvas_width = self.canvas.winfo_width()
        self.canvas.bind_all('<KeyPress-Left>', self.turn_left)
        self.canvas.bind_all('<KeyPress-Right>', self.turn_right)

    def draw(self):
        self.canvas.move(self.id, self.x, 0)
        pos = self.canvas.coords(self.id)
        if pos[0] <= 0:
            self.x = 0
        elif pos[2] >= self.canvas_width:
            self.x = 0

    def turn_left(self, evt):
        self.x = -4

    def turn_right(self, evt):
        self.x = 4


class Scoreboard:
    def __init__(self, canvas):
        self.canvas = canvas
        self.score = 0
        self.id = canvas.create_text(60, 20, text=f"Score: {self.score}", fill="black", font=("Arial", 14, "bold"))

    def increase_score(self):
        self.score += 1
        self.canvas.itemconfig(self.id, text=f"Score: {self.score}")


def start_game(event=None):
    global game_running
    game_running = True
    start_button.place_forget()
    run_game()

def show_game_over():
    global game_running
    game_running = False
    canvas.create_text(250, 200, text="GAME OVER", fill="red", font=("Arial", 24, "bold"))


def run_game():
    global ball, paddle, game_running
    while game_running and not ball.hit_bottom:
        ball.draw()
        paddle.draw()
        tk.update_idletasks()
        tk.update()
        time.sleep(0.01)

    if ball.hit_bottom:
        show_game_over()




tk = Tk()
tk.title('Ball Game')
tk.resizable(0, 0)
tk.wm_attributes('-topmost', 1)

canvas = Canvas(tk, width=500, height=400, bd=0, highlightthickness=0, bg="white")
canvas.pack()
tk.update()

scoreboard = Scoreboard(canvas)
paddle = Paddle(canvas, 'blue')
ball = Ball(canvas, paddle, 'red', scoreboard)
game_running = False


start_button = Button(tk, text="Start Game", font=("Arial", 12, "bold"), bg="green", fg="white", command=start_game)
start_button.place(x=210, y=170)



tk.mainloop()

    
