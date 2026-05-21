# # tasks = []


# # def show_tasks():
# #     if not tasks:
# #         print("\nВаш список дел пока пуст!")
# #     else:
# #         print("\n=== ВАШ СПИСОК ДЕЛ ===")
# #         for index, task in enumerate(tasks, 1):
# #             print(f"{index}. {task}")
# #     print("=" * 22)


# # def add_task():
# #     task = input("\nВведите новую задачу: ").strip()
# #     if task:
# #         tasks.append(task)
# #         print("✅ Задача успешно добавлена!")
# #     else:
# #         print("❌ Задача не может быть пустой!")


# # def edit_task():
    
# #     show_tasks()
# #     if not tasks:
# #         return

# #     try:
# #         number = int(input("\nВведите номер задачи для изменения: "))
# #         if 1 <= number <= len(tasks):
# #             new_task = input("Введите новый текст задачи: ").strip()
# #             if new_task:
# #                 tasks[number - 1] = new_task
# #                 print("🔄 Задача успешно обновлена!")
# #             else:
# #                 print("❌ Текст задачи не может быть пустым!")
# #         else:
# #             print("❌ Задачи с таким номером не существует!")
# #     except ValueError:
# #         print("❌ Пожалуйста, введите корректное число!")


# # def delete_task():
# #     show_tasks()
# #     if not tasks:
# #         return

# #     try:
# #         number = int(input("\nВведите номер задачи для удаления: "))
# #         if 1 <= number <= len(tasks):
# #             removed = tasks.pop(number - 1)
# #             print(f"🗑️ Задача '{removed}' успешно удалена!")
# #         else:
# #             print("❌ Задачи с таким номером не существует!")
# #     except ValueError:
# #         print("❌ Пожалуйста, введите корректное число!")


# # while True:
# #     print("\n[1] Показать задачи | [2] Добавить | [3] Изменить | [4] Удалить | [5] Выход")
# #     choice = input("Выберите действие (1-5): ").strip()

# #     if choice == "1":
# #         show_tasks()
# #     elif choice == "2":
# #         add_task()
# #     elif choice == "3":
# #         edit_task()
# #     elif choice == "4":
# #         delete_task()
# #     elif choice == "5":
# #         print("\n Пакеда!")
# #         break
# #     else:
# #         print("❌ Неверный ввод, выберите пункт от 1 до 5.")








# import tkinter as tk
# from tkinter import messagebox, simpledialog

# root = tk.Tk()
# root.title("Мой Список Дел")
# root.geometry("400x450")
# root.configure(bg="#f0f0f0")


# tasks = []


# def update_listbox():
#     task_listbox.delete(0, tk.END)
#     for task in tasks:
#         task_listbox.insert(tk.END, task)


# def add_task():
#     task = task_entry.get().strip()
#     if task:
#         tasks.append(task)
#         update_listbox()
#         task_entry.delete(0, tk.END)
#     else:
#         messagebox.showwarning("Внимание", "Поле ввода не должно быть пустым!")


# def edit_task():
    
#     try:
#         selected_index = task_listbox.curselection()[0]
#         current_task = tasks[selected_index]

#         new_task = simpledialog.askstring(
#             "Изменение задачи", "Редактируйте задачу:", initialvalue=current_task
#         )

#         if new_task and new_task.strip():
#             tasks[selected_index] = new_task.strip()
#             update_listbox()
#         elif new_task is not None:
#             messagebox.showwarning(
#                 "Внимание", "Текст задачи не может быть пустым!"
#             )
#     except IndexError:
#         messagebox.showwarning(
#             "Ошибка", "Пожалуйста, сначала выберите задачу из списка!"
#         )


# def delete_task():
#     try:
#         selected_index = task_listbox.curselection()[0]
#         tasks.pop(selected_index)
#         update_listbox()
#     except IndexError:
#         messagebox.showwarning(
#             "Ошибка", "Пожалуйста, сначала выберите задачу для удаления!"
#         )



# task_entry = tk.Entry(root, font=("Arial", 12), width=25)
# task_entry.pack(pady=15)

# add_button = tk.Button(
#     root,
#     text="Добавить задачу",
#     font=("Arial", 10, "bold"),
#     bg="#B0E2B2",
#     fg="white",
#     width=20,
#     command=add_task,
# )
# add_button.pack(pady=5)

# task_listbox = tk.Listbox(
#     root, font=("Arial", 12), width=35, height=12, selectbackground="#a6a6a6"
# )
# task_listbox.pack(pady=15)

# button_frame = tk.Frame(root, bg="#f0f0f0")
# button_frame.pack()

# edit_button = tk.Button(
#     button_frame,
#     text="Изменить",
#     font=("Arial", 10),
#     bg="#E9B3D6",
#     fg="white",
#     width=12,
#     command=edit_task,
# )
# edit_button.pack(side=tk.LEFT, padx=10)

# delete_button = tk.Button(
#     button_frame,
#     text="Удалить",
#     font=("Arial", 10),
#     bg="#DE4338",
#     fg="white",
#     width=12,
#     command=delete_task,
# )
# delete_button.pack(side=tk.LEFT, padx=10)

# root.mainloop()







# from tkinter import *

# root = tk.TK()
# root.title("Заметки Кати")
# root.geometry("300x400")

# notes = []

# def show():
#     listbox.delete(0, END)
#     for item in notes:
#         listbox.insert(END, item)

#         def add():
#             text = entry.get()
#     if text:
#         notes.append("Катя: {text}")
#         show()
#         entry.delete(0, END)
        
#         def edit():
#     try: index = listbox.curselection()[0]
#         text = entry.get()
#         if text:
#             notes[index] = "Катя: {text}"
#             show()
#             entry.delete(0, END)
#     except IndexError:
#         pass 

#     def delete():
#     try:
#         index = listbox.curselection()[0]
#         notes.pop(index)
#         show()
#     except IndexError:
#         pass

# entry = tk.Entry(root, width=30)
# entry.pack(pady=10)

# Button(root, text="Добавить", command=add).pack(pady=2)
# Button(root, text="Изменить", command=edit).pack(pady=2)
# Button(root, text="Удалить", command=delete).pack(pady=2)

# listbox = Listbox(root, width=35, height=15)
# listbox.pack(pady=10)

# root.mainloop()



            













from tkinter import *

root = Tk()
root.title("Заметки Кати")
root.geometry("300x400")

notes = []


def show():
    listbox.delete(0, END)
    for item in notes:
        listbox.insert(END, item)


def add():
    text = entry.get()
    if text:
        notes.append(f"Катя: {text}")
        show()
        entry.delete(0, END)


def edit():
    try:
        index = listbox.curselection()[0]
        text = entry.get()
        if text:
            notes[index] = f"Катя: {text}"
            show()
            entry.delete(0, END)
    except IndexError:
        pass


def delete():
    try:
        index = listbox.curselection()[0]
        notes.pop(index)
        show()
    except IndexError:
        pass


entry = Entry(root, width=30)
entry.pack(pady=10)

Button(root, text="Добавить", command=add).pack(pady=2)
Button(root, text="Изменить", command=edit).pack(pady=2)
Button(root, text="Удалить", command=delete).pack(pady=2)

listbox = Listbox(root, width=35, height=15)
listbox.pack(pady=10)

root.mainloop()






























