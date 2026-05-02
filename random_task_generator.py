import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import datetime

HISTORY_FILE = "task_history.json"

class TaskGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("700x550")
        self.root.resizable(False, False)

        # Предопределённые задачи (тип, название)
        self.predefined_tasks = [
            ("Учёба", "Прочитать статью по Python"),
            ("Учёба", "Решить 3 задачи по алгоритмам"),
            ("Спорт", "Сделать зарядку (15 мин)"),
            ("Спорт", "Пробежка 2 км"),
            ("Работа", "Написать отчёт"),
            ("Работа", "Проверить почту"),
            ("Учёба", "Посмотреть лекцию"),
            ("Спорт", "Йога 10 минут"),
            ("Работа", "Позвонить клиенту"),
        ]

        self.history = []
        self.load_history()
        self.filter_var = tk.StringVar(value="Все")

        self.create_widgets()
        self.update_task_list()

    def create_widgets(self):
        # Рамка генерации
        gen_frame = tk.LabelFrame(self.root, text="Генерация задачи", padx=10, pady=10)
        gen_frame.pack(fill="x", padx=10, pady=5)

        tk.Button(gen_frame, text="🎲 Сгенерировать задачу", command=self.generate_task,
                  bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).pack(pady=5)

        self.current_task_label = tk.Label(gen_frame, text="", font=("Arial", 11, "italic"), fg="blue")
        self.current_task_label.pack(pady=5)

        # Рамка истории
        history_frame = tk.LabelFrame(self.root, text="История задач", padx=10, pady=10)
        history_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Фильтр
        filter_frame = tk.Frame(history_frame)
        filter_frame.pack(fill="x", pady=5)

        tk.Label(filter_frame, text="Фильтр по типу:").pack(side="left", padx=5)
        types = ["Все", "Учёба", "Спорт", "Работа"]
        self.filter_combo = ttk.Combobox(filter_frame, values=types, textvariable=self.filter_var, state="readonly")
        self.filter_combo.pack(side="left", padx=5)
        self.filter_combo.bind("<<ComboboxSelected>>", lambda e: self.update_task_list())

        # Список истории
        scrollbar = tk.Scrollbar(history_frame)
        scrollbar.pack(side="right", fill="y")

        self.history_listbox = tk.Listbox(history_frame, yscrollcommand=scrollbar.set, font=("Courier", 9))
        self.history_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.history_listbox.yview)

        # Добавление задачи
        add_frame = tk.LabelFrame(self.root, text="Добавить свою задачу", padx=10, pady=10)
        add_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(add_frame, text="Название задачи:").grid(row=0, column=0, sticky="w", padx=5)
        self.new_task_entry = tk.Entry(add_frame, width=40)
        self.new_task_entry.grid(row=0, column=1, padx=5)

        tk.Label(add_frame, text="Тип:").grid(row=1, column=0, sticky="w", padx=5)
        self.new_task_type = ttk.Combobox(add_frame, values=["Учёба", "Спорт", "Работа"], state="readonly")
        self.new_task_type.grid(row=1, column=1, padx=5, pady=5)
        self.new_task_type.current(0)

        tk.Button(add_frame, text="➕ Добавить задачу", command=self.add_custom_task,
                  bg="#FFC107").grid(row=2, column=0, columnspan=2, pady=5)

        tk.Button(self.root, text="🗑 Очистить историю", command=self.clear_history,
                  bg="#F44336", fg="white").pack(pady=5)

    def generate_task(self):
        if not self.predefined_tasks:
            messagebox.showwarning("Нет задач", "Добавьте хотя бы одну задачу")
            return

        task_type, task_name = random.choice(self.predefined_tasks)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append({"task": task_name, "type": task_type, "date": timestamp})
        self.save_history()
        self.update_task_list()
        self.current_task_label.config(text=f"✓ {task_name} (тип: {task_type})")

    def update_task_list(self):
        self.history_listbox.delete(0, tk.END)
        filter_type = self.filter_var.get()
        for entry in reversed(self.history):
            if filter_type == "Все" or entry["type"] == filter_type:
                self.history_listbox.insert(tk.END, f"[{entry['date']}] ({entry['type']}) {entry['task']}")

    def add_custom_task(self):
        task_name = self.new_task_entry.get().strip()
        task_type = self.new_task_type.get()

        # Проверка на пустую строку
        if not task_name:
            messagebox.showerror("Ошибка", "Название задачи не может быть пустым!")
            return

        self.predefined_tasks.append((task_type, task_name))
        self.new_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", f"Задача «{task_name}» добавлена!")

    def clear_history(self):
        if messagebox.askyesno("Подтверждение", "Удалить всю историю?"):
            self.history = []
            self.save_history()
            self.update_task_list()
            self.current_task_label.config(text="")

    def save_history(self):
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def load_history(self):
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                    self.history = json.load(f)
            except:
                self.history = []

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGenerator(root)
    root.mainloop()