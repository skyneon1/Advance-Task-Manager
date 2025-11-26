# Smart Task Management

A Django-based task management application for organizing and tracking your tasks efficiently.

## Project Structure

```
smart-task-management/
├── db.sqlite3              # SQLite database file
├── manage.py               # Django management script
├── core/                   # Main application directory
│   ├── apps.py            # App configuration
│   ├── models.py          # Database models
│   ├── urls.py            # URL routing
│   ├── views.py           # View handlers
│   ├── migrations/        # Database migrations
│   ├── templates/         # HTML templates
│   │   └── index.html
│   └── __pycache__/       # Cached files
├── task_manager/          # Project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # Project-level URL configuration
│   ├── asgi.py            # ASGI configuration
│   ├── wsgi.py            # WSGI configuration
│   └── __pycache__/       # Cached files
```

## Getting Started

### Prerequisites

- Python 3.8+
- Django 3.2+
- SQLite3

### Installation

1. Clone the repository or navigate to the project directory
2. Install dependencies:
   ```bash
   pip install django
   ```

3. Apply migrations:
   ```bash
   python manage.py migrate
   ```

4. Run the development server:
   ```bash
   python manage.py runserver
   ```

5. Open your browser and visit `http://localhost:8000`

## Features

- Task management interface
- SQLite database for persistent storage
- Django admin panel for management

## Development

### Create a superuser for admin access:
```bash
python manage.py createsuperuser
```

### Make database migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Run tests:
```bash
python manage.py test
```

## License

This project is open source and available under the MIT License.