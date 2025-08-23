# this is where the main program will be written
from db import add_task
from db import list_tasks
from db import show_table_schema
from db import drop_tasks_table
from db import remove_tasks
from db import mark_complete

def display_tasks():
    tasks = list_tasks()
    if not tasks:
        print("no pending tasks")
        return
    print("your tasks:")
    print('-' * 40)
    for task in tasks:
        task_id = task[0]
        title = task[1]
        due_date = task[2]
        is_completed = task[3]
        if is_completed == 0:
            status = 'pending'
        else:
            status = 'completed'
        print(f"ID: {task_id}")
        print(f"Task Title: {title}")
        print(f"Due Date: {due_date}")
        print(f"Status: {status}")
        print("-" * 40)

add_task('test_1', '27-08-2025', 0)
add_task('test_2', None,)
add_task('test_3')
display_tasks()

















