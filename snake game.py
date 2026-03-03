from tkinter import*
import random
window = Tk()
window.title('Snake')
window.geometry('500x500')

WIDTH = 500
HEIGHT = 500
SEG_SIZE = 15
IN_GAME = True
c = Canvas(window, width =WIDTH,height =HEIGHT, bg = '#003300')
c.grid()
c.focus_set()
class Segment:
    def __init__(self,x,y):
        self.instance = c.create_rectangle(x,y,x+SEG_SIZE,y+SEG_SIZE,fill = 'white')
class Snake:
    def __init__(self,segments):
        self.segments = segments
        self.mapping = {'Down':(0,1),'Up':(0,-1),'Left':(-1,0),'Right':(1,0)}
        self.vector = self.mapping['Right']
    def move(self):
        for index in range(len(self.segments)-1):
            segment = self.segments[index].instance
            x1,y1,x2,y2 = c.coords(self.segments[index+1].instance)
            c.coords(segment,x1,y1,x2,y2)
        x1,y1,x2,y2 = c.coords(self.segments[-2].instance)
        c.coords(
            self.segments[-1].instance,
            x1 + self.vector[0]*SEG_SIZE,
            y1 + self.vector[1]*SEG_SIZE,
            x2 + self.vector[0]*SEG_SIZE,
            y2 + self.vector[1]*SEG_SIZE
        )
    def change_direction(self,event):
        if event.keysym in self.mapping:
            self.vector = self.mapping[event.keysym]
    def add_segment(self):
        last_seg = c.coords(self.segments[0].instance)
        x = last_seg[2] - SEG_SIZE
        y = last_seg[3] - SEG_SIZE
        self.segments.insert(0,Segment(x,y))
def create_block():
    global BLOCK
    posx = SEG_SIZE * (random.randint(1,(WIDTH-SEG_SIZE) // SEG_SIZE))
    posy = SEG_SIZE * (random.randint(1,(HEIGHT-SEG_SIZE) // SEG_SIZE))
    BLOCK = c.create_oval(posx,posy,posx + SEG_SIZE,posy + SEG_SIZE,fill ='red')
def main():
    global IN_GAME
    if IN_GAME:
        s.move()
        head_coords = c.coords(s.segments[-1].instance)
        x1,y1,x2,y2 = head_coords
        if x1< 0 or x2 > WIDTH or y1 < 0 or y2 > HEIGHT:
            IN_GAME = False
            c.create_text(200,150,text ='GAME OVER!',fill = 'red',font =('Arial',15,'bold'),justify = CENTER)
        else:
            items = c.find_overlapping(x1, y1, x2, y2)
            if BLOCK in items:
                s.add_segment()
                c.delete(BLOCK)
                create_block()
            for i in range(len(s.segments) -1):
                if c.coords(s.segments[i].instance) == head_coords:
                    IN_GAME = False
                    c.create_text(200,150,text ='GAME OVER!',fill = 'red',font =('Arial',15,'bold'),justify = CENTER)
                    break

        window.after(100,main)


                
            

unit1 = Segment(100,100)
unit2 = Segment(84,100)
unit3 = Segment(68,100)
segments = [unit1,unit2,unit3]
s = Snake(segments)
c.bind('<KeyPress>',s.change_direction)
create_block()
main()
window.mainloop()
