import tkinter as tk
import random

CELL_SIZE = 20
WIDTH = 400
HEIGHT = 400
DELAY = 180

class SnakeGame(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.pack()
        self.canvas = tk.Canvas(self, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()
        self.bind_keys()
        self.start_game()
        self.after(DELAY, self.game_loop)

    def start_game(self):
        self.snake = [(WIDTH//2, HEIGHT//2)]
        self.direction = "Right"
        self.next_direction = "Right"
        self.score = 0
        self.food = self.place_food()
        self.food_color = "red"
        self.food_value = 1
        self.game_over = False
        self.update_canvas()

    def place_food(self):
        while True:
            x = random.randint(0, (WIDTH // CELL_SIZE) - 1) * CELL_SIZE
            y = random.randint(0, (HEIGHT // CELL_SIZE) - 1) * CELL_SIZE
            if (x, y) not in self.snake:
                if random.random() < 0.2:
                    self.food_color = "yellow"
                    self.food_value = random.randint(2, 3)
                else:
                    self.food_color = "red"
                    self.food_value = 1
                return (x, y)

    def bind_keys(self):
        self.master.bind("<Up>", lambda e: self.change_direction("Up"))
        self.master.bind("<Down>", lambda e: self.change_direction("Down"))
        self.master.bind("<Left>", lambda e: self.change_direction("Left"))
        self.master.bind("<Right>", lambda e: self.change_direction("Right"))

    def change_direction(self, new_dir):
        opposite = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if new_dir != opposite[self.direction]:
            self.next_direction = new_dir

    def game_loop(self):
        if not self.game_over:
            self.move_snake()
            self.update_canvas()
            self.after(DELAY, self.game_loop)

    def move_snake(self):
        self.direction = self.next_direction
        head_x, head_y = self.snake[0]

        if self.direction == "Up":
            head_y -= CELL_SIZE
        elif self.direction == "Down":
            head_y += CELL_SIZE
        elif self.direction == "Left":
            head_x -= CELL_SIZE
        elif self.direction == "Right":
            head_x += CELL_SIZE

        head_x %= WIDTH
        head_y %= HEIGHT

        new_head = (head_x, head_y)

        if new_head in self.snake:
            self.show_game_over()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += self.food_value
            self.food = self.place_food()
        else:
            self.snake.pop()

    def update_canvas(self):
        self.canvas.delete("all")
        for i in range(0, WIDTH, CELL_SIZE):
            self.canvas.create_line([(i, 0), (i, HEIGHT)], fill="#222")
        for i in range(0, HEIGHT, CELL_SIZE):
            self.canvas.create_line([(0, i), (WIDTH, i)], fill="#222")
        for i, (x, y) in enumerate(self.snake):
            color = "lime" if i == 0 else "green"
            self.canvas.create_rectangle(x, y, x+CELL_SIZE, y+CELL_SIZE, fill=color)
        fx, fy = self.food
        self.canvas.create_rectangle(fx, fy, fx+CELL_SIZE, fy+CELL_SIZE, fill=self.food_color)
        self.canvas.create_text(60, 10, text=f"Score: {self.score}", fill="white", font=("Verdana", 12, "bold"))

    def show_game_over(self):
        self.game_over = True
        over = tk.Toplevel(self)
        over.title("Game Over")
        tk.Label(over, text="Game Over!", font=("Verdana", 30, "bold")).pack(padx=20, pady=20)
        tk.Label(over, text=f"Score: {self.score}", font=("Verdana", 20)).pack(pady=10)
        tk.Button(over, text="New Game", command=lambda: [self.start_game(), over.destroy()]).pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Snake Game")
    game = SnakeGame(root)
    root.mainloop()
