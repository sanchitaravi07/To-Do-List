# To-Do-List
A beginner-friendly Python To-Do List Application that allow users to add, view, complete and delete tasks. The project uses JSON file storage to save tasks permanently, so the data is available even after closing and reopening the program.

## Features
- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- View completed tasks
- Handle invalid menu choices
- Save tasks using JSON File Storage
- Load previously saved tasks when the program starts

## Technologies used
- Python
- JSON
- File Handling

## How it works
The program stores each task as a dictionary containing the task name and its completion status.
Example:
''' python
{
"task": "Study Python" ,
"status": "Not Completed"
}

