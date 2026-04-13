# Django Task & Project Manager

This is a simple but robust Task and Project Management application built with Django. It allows users to register, log in, create projects, and manage tasks within those projects.

## Project Structure (MTV)

The project follows Django's Model-Template-View (MTV) architecture:

*   **Models (`tasks/models.py`):** Defines the database schema.
    *   `Project`: Represents a project, linked to a user (owner).
    *   `Task`: Represents a task, linked to a `Project` and an assigned user.
*   **Views (`tasks/views.py`):** Contains the business logic for handling user requests. It uses Django's class-based views for CRUD operations (Create, Read, Update, Delete).
*   **Templates (`tasks/templates/tasks/`):** The HTML files that render the user interface. A base template (`base.html`) is used for a consistent layout.
*   **URLs (`tasks/urls.py` & `config/urls.py`):** Maps URLs to their corresponding views.
*   **Forms (`tasks/forms.py`):** Defines forms for creating and updating projects and tasks, including custom validation logic.

## Setup and Installation

Follow these steps to get the project running on your local machine.

### 1. Prerequisites
*   Python 3.x
*   `pip` (Python package installer)

### 2. Clone the Repository
```bash
git clone <your-repository-url>
cd django-tsk-mngr
```

### 3. Create and Activate a Virtual Environment
It's highly recommended to use a virtual environment to manage project dependencies.

**On Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
Install all required packages.

```bash
pip install Django~=6.0
```

### 5. Apply Database Migrations
This command creates the database schema based on your models.

```bash
python manage.py migrate
```

### 6. Create a Superuser
A superuser is required to access the Django admin panel.

```bash
python manage.py createsuperuser
```
Follow the prompts to create a username, email, and password.

### 7. Run the Development Server
```bash
python manage.py runserver
```
The application will be available at `http://127.0.0.1:8000/`.

## Usage

1.  **Access the Application:** Open your web browser and go to `http://127.0.0.1:8000/`.
2.  **Login:** You will be redirected to the login page. Use the superuser credentials you created, or register a new user.
3.  **Create a Project:** From the main dashboard, click "Create New Project" to add a new project.
4.  **View Project Details:** Click on any project title to see its details and associated tasks.
5.  **Manage Tasks:** Within a project's detail page, you can add, edit, or delete tasks.
6.  **Admin Panel:** Access the admin interface at `http://127.0.0.1:8000/admin/` to manage users, projects, and tasks with a powerful backend UI.