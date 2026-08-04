tasks = []

def menu():
  print("1. View tasks")
  print("2. Add task")
  print("3. Delete task")
  print("4. Exit")
  
def view_tasks():
  if not tasks:
    print("No tasks available.")
  else:
    for i, task in enumerate(tasks):
      print(f'{i+1}. {task}')
      
def add_task():
  task = input("Add a task to complete")
  tasks.append(task)
  print("Task added!")

def remove_task():
  if not tasks:
    print("No tasks available.")
  else:
   removetask = int(input("What number task would you like to remove?"))
   tasks.pop(removetask - 1)
   print("Task removed!")

def main():
  menu()
  while True:
    choice = input("What would you like to do?")
    if choice == '1':
      view_tasks()
    elif choice == '2':
      add_task()
    elif choice == '3':
      remove_task()
    elif choice == '4':
      print("Goodbye!")
      break

main()