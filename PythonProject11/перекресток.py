import tkinter as tk
from tkinter import messagebox


class CrossroadApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Перекресток")
        self.root.geometry("700x500")

        # Приветствие
        messagebox.showinfo("Привет", "Изучай правила дорожного движения!")

        # Меню
        menubar = tk.Menu(root)

        # Файл
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Выход", command=root.quit)
        menubar.add_cascade(label="Файл", menu=file_menu)

        # Светофоры
        light_menu = tk.Menu(menubar, tearoff=0)
        light_menu.add_command(label="Красный", command=lambda: self.show_item("Красный свет", "красный"))
        light_menu.add_command(label="Желтый", command=lambda: self.show_item("Желтый свет", "желтый"))
        light_menu.add_command(label="Зеленый", command=lambda: self.show_item("Зеленый свет", "зеленый"))
        menubar.add_cascade(label="Светофоры", menu=light_menu)

        # Перекрестки
        cross_menu = tk.Menu(menubar, tearoff=0)
        cross_menu.add_command(label="Простой", command=lambda: self.show_item("Простой перекресток", "перекресток"))
        cross_menu.add_command(label="С зеброй", command=lambda: self.show_item("Перекресток с зеброй", "зебра"))
        menubar.add_cascade(label="Перекрестки", menu=cross_menu)

        # Знаки
        sign_menu = tk.Menu(menubar, tearoff=0)
        sign_menu.add_command(label="Стоп", command=lambda: self.show_item("Знак Стоп", "стоп"))
        sign_menu.add_command(label="Пешеход", command=lambda: self.show_item("Пешеходный переход", "пешеход"))
        menubar.add_cascade(label="Знаки", menu=sign_menu)

        root.config(menu=menubar)

        # Окно
        self.canvas = tk.Canvas(root, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Текст
        self.text_label = tk.Label(root, text="Выберите пункт меню", font=("Arial", 16))
        self.text_label.pack(pady=10)

        # Кнопки
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Назад", command=self.prev_item).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Далее", command=self.next_item).pack(side=tk.LEFT, padx=5)

        # Данные
        self.items = [
            ("Красный свет", "красный"),
            ("Желтый свет", "желтый"),
            ("Зеленый свет", "зеленый"),
            ("Простой перекресток", "перекресток"),
            ("Перекресток с зеброй", "зебра"),
            ("Знак Стоп", "стоп"),
            ("Пешеходный переход", "пешеход")
        ]
        self.current = 0

    def show_item(self, text, item_type):
        self.text_label.config(text=text)
        self.canvas.delete("all")

        if item_type == "красный":
            self.canvas.create_oval(250, 100, 350, 200, fill="red")
        elif item_type == "желтый":
            self.canvas.create_oval(250, 100, 350, 200, fill="yellow")
        elif item_type == "зеленый":
            self.canvas.create_oval(250, 100, 350, 200, fill="green")
        elif item_type == "перекресток":
            self.canvas.create_line(100, 150, 500, 150, width=5)
            self.canvas.create_line(300, 50, 300, 250, width=5)
        elif item_type == "зебра":
            self.canvas.create_line(100, 150, 500, 150, width=5)
            for i in range(10):
                self.canvas.create_line(200 + i * 20, 145, 200 + i * 20, 155, width=3)
        elif item_type == "стоп":
            self.canvas.create_rectangle(250, 100, 350, 200, fill="red")
            self.canvas.create_text(300, 150, text="СТОП", font=("Arial", 20), fill="white")
        elif item_type == "пешеход":
            self.canvas.create_rectangle(250, 100, 350, 200, fill="blue")
            self.canvas.create_oval(290, 110, 310, 130, fill="white")
            self.canvas.create_line(300, 130, 300, 170, fill="white", width=3)
            self.canvas.create_line(300, 140, 280, 150, fill="white", width=2)
            self.canvas.create_line(300, 140, 320, 150, fill="white", width=2)
            self.canvas.create_line(300, 170, 285, 190, fill="white", width=3)
            self.canvas.create_line(300, 170, 315, 190, fill="white", width=3)

    def prev_item(self):
        self.current = (self.current - 1) % len(self.items)
        text, item_type = self.items[self.current]
        self.show_item(text, item_type)

    def next_item(self):
        self.current = (self.current + 1) % len(self.items)
        text, item_type = self.items[self.current]
        self.show_item(text, item_type)


if __name__ == "__main__":
    root = tk.Tk()
    app = CrossroadApp(root)
    root.mainloop()