tasks = []

while True:
    print("\n --- TO-DO LIST ---")
    print("1. Add Tasks")
    print("2. View Tasks")
    print("3. Remove Tasks")
    print("4. Exit")
    
    
    try:
        choice = int(input("Enter your choice (1-4): "))
    except:
        print("Please enter a valid integer.")
    #Add Tasks
    if choice == 1:
        task = input("Enter the task: ")
        tasks.append(task)
        print("Task added!")
        
    #View tasks
    elif choice == 2:
        if len(tasks) == 0:
            print("No tasks availible.")
        else:
            print("\nYour Tasks: ")
            for i in range(len(tasks)):
                print(f"{i + 1}.{tasks[i]}")
    #Remove Task  
    elif choice == 3:
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")
            
            num = int(input("Enter task number to remove: "))
            
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Removed task: {removed}")
            else:
                print("Invalid task number.")
            
            #Exit
    elif choice == 4:
            print("Goodbye!")
            break
            
    else:
        print("Invalid choice, Please try again.")
            
       