# Import modules for JSON file storage and file checking

import json
import os

#Store all tasks in a list
to_do_tasks=[]

if os.path.exists("tasks.json"):
    with open("tasks.json","r") as file:
        to_do_tasks=json.load(file)        
else:
    to_do_tasks=[]
    
while True:
    print("\n")
    print("======= TO-DO-LIST =======")
    print("1. Add tasks")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. View Completed Tasks")
    print("6. Exit")
    
    choice=int(input("Enter your choice:"))
    
    if choice==1:
        task=input("Enter your task:")
        task_data={
            "task": task,
            "status": "Not Completed"
        }
        
        to_do_tasks.append(task_data)
        with open("tasks.json","w") as file:
            json.dump(to_do_tasks,file)
            
        print("Task added successfullyy!!")
        
        
    elif choice==2:
        if len(to_do_tasks)==0:
            print("No tasks has been added yet.")
        else:
            for to_do_task in to_do_tasks:
                        print(to_do_task["task"],":", to_do_task["status"])
                        
                        
    elif choice==3:
        search_task=input("enter the task to be marked as completed:")
        found=False
        for to_do_task in to_do_tasks:
            if to_do_task["task"]==search_task:
                to_do_task["status"]="Completed"
                found=True
        
        # Save updated tasks here
        with open("tasks.json","w") as file:
            json.dump("to_do_tasks",file) 
            if found:
                print("task completed!!!!")
            else:
                print("Task not found.")
                
                
    elif choice==4:
        delete_task=input("Which task you need to delete:")
        
        found=False
        for to_do_task in to_do_tasks:
            if to_do_task["task"]==delete_task:
                to_do_tasks.remove(to_do_task)
                found=True
                with open("tasks,json","w") as file:
                    json.dump("to_do_tasks",file)
                    if found:
                        print("Task Deleted")
                    else:
                        print("Task not found to delete")
                        
                        
    elif choice==5:
        completed_found=False
        for to_do_task in to_do_tasks:
            if to_do_task["status"]=="Completed":
                print(to_do_task["task"])
                completed_found=True
                
        if completed_found== False:
            print("No completed tasks.") 
            
            
    elif choice==6:
        print("Exiting To-Do list...")
        break   
    
    else:
        print("PLease select the correct option")        
                
                                                    
            
        
        