import json

# decide storage location
task_storage='./to-do-app/storage.json'


# load all tasks
def load_tasks():
    try:
     with open(task_storage,'r')as f:
        return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


# add task
def add_task(tasks):
    task=input('enter task you want to add:')
    if task and task not in tasks:
        tasks[task]='pending'
        print(f'{tasks[task]} added successfully!')
    else:
        print('task already exist or invalid task')    



# delete task
def delete_task(tasks):
    task=input('enter task you want to add:')
    if task in tasks:
        del tasks[task]
        print('task deleted successfully')
    else:
        print('task not found')    


# save and exit
def save_and_exit(tasks):
    if(tasks):
        with open(task_storage,'w') as f:
            json.dump(tasks,f,indent=4)


    else:
        print('no task found!')

# show task
def show_task(tasks):
    if (tasks):
        for i, (task,status) in enumerate(tasks.items(),start=1):
            print(f"{i}. {task} [{status}]")

# update task
def update_task(tasks):
    show_task(tasks)
    task = input("Enter task to update: ").strip()
    if task in tasks:
        new_status = input("Enter new status (done/pending): ").strip().lower()
        if new_status in ["done", "pending"]:
            tasks[task] = new_status
            print(f"🔄 Task '{task}' updated to [{new_status}].")
        else:
            print("⚠️ Invalid status. Use 'done' or 'pending'.")

# main function
def main():
    tasks=load_tasks()
    while True:
        print("\n--- Todo List Menu ---")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Update Task")
        print("5. Save & Exit")

        # take choice from user
        choice=int(input('enter your choice:'))

        if choice==1:
            show_task(tasks)
        elif choice==2:
            add_task(tasks)
        elif choice==3:
            delete_task(tasks)
        elif choice==4:
           update_task(tasks)
        elif choice==5:
            save_and_exit(tasks)
            break
        else:
            print('invalid choice,Try again')



main() 
