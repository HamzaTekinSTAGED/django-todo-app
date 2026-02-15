# ToDoapp

A ToDo app based on Django backend

## Features

- **User Register and Login** – Django auth
- **Personal ToDo list** – every user creates his/her own lists
- **List and Item management** – creating lists, adding items, marking completed items.
- **Bootstrap 4 interface** – forms with django-crispy-forms 

## Requirements

- Python 3.10+
- pip

## SetUp

### 1. Creating Virtual Environment (optional)

```bash
cd toDoapp
python -m venv venv
```

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
source venv/bin/activate
```
### 2. Installing Dependencies

All dependencies are defined in the `requirements.txt` file. Installation:

```bash
pip install -r requirements.txt
```
This command installs:
- **Django** – Web framework
- **django-crispy-forms** – Form templates
- **crispy-bootstrap4** – Bootstrap 4 theme

### 3. Database and Server

```bash
python manage.py migrate
python manage.py runserver
```

in the browser: **http://127.0.0.1:8000/**

## Project Structure

```
toDoapp/
├── manage.py
├── requirements.txt
├── toDoapp/           # main Django project
│   ├── settings.py
│   └── urls.py
├── mainapp/           # To-do lists and items
├── register/          # User Register
└── venv/              # Virtual Environment (after creating)
```
## Usage

1. **Registration:** Create a new account from the `/register/` page.
2. **Login:** Log in with `/login/`.
3. **Creating a List:** Add a new to-do list after logging in.
4. **Items:** Click on the list to add items or mark completed ones.

## Development

To update dependencies after adding a new package:

```bash
pip freeze > requirements.txt
```

Or by simply adding project packages:

```bash
pip install <paket-adı>
pip freeze | findstr "Django crispy" >> requirements.txt
```

---

**Django 5.1** · **SQLite** (Default Database)
