#for GUI

import tkinter as tk
from tkinter import messagebox
#importing exisiting function
from db import list_tasks

#creating the main window
root = tk.Tk()
root.title("Task Manager")
#set window size
root.geometry("500x480")
#starting the gui loop

#function to refresh the list of tasks
# def refresh_tasks():
#     listbox.delete(0, tk.END)
#     tasks = list_tasks()
#     for task in tasks:
#         task_id, title,    

listbox = tk.Listbox(root, width = 80)
listbox.pack(pady = 20)

def refresh_tasks():
    listbox.delete(0, tk.END)
    tasks = list_tasks()
    for task in tasks:
        task_id, title, due_date, is_complete = task
        status = "✓" if is_complete else "✗"
        display_text = f"{task_id}: {title} (Due: {due_date if due_date else 'No due date'}) [{status}]"
        listbox.insert(tk.END, display_text)

refresh_button = tk.Button(root, text = 'Refresh Tasks', command = refresh_tasks)
refresh_button.pack(pady = 20)

# refresh_tasks() # calling to populate the list box.


title_entry = tk.Entry(root, width=40)
title_entry.pack(pady=5)

due_date_entry = tk.Entry(root, width=40)
due_date_entry.pack(pady=5)

def add_task_gui():
    title = title_entry.get()
    due_date = due_date_entry.get()
    from db import add_task
    add_task(title, due_date)
    refresh_tasks()

add_button = tk.Button(root, text='Add Task', command=add_task_gui)
add_button.pack(pady=5)

def DropTasks_gui():
    from db import drop_tasks_table
    drop_tasks_table()
    refresh_tasks()

reset_tasks_button = tk.Button(root, text = 'Reset Tasks List', command = DropTasks_gui)
reset_tasks_button.pack(pady = 10)


completed_task_id_entry = tk.Entry(root, width = 40)
completed_task_id_entry.pack(pady = 5)

def MarkComplete_gui():
    task_id_complete = completed_task_id_entry.get()
    from db import mark_complete
    message = mark_complete(task_id_complete)
    messagebox.showinfo("", message)
    refresh_tasks()


mark_task_complete = tk.Button(root, text = 'Mark Complete', command = MarkComplete_gui)
mark_task_complete.pack(pady = 10)



root.mainloop()

