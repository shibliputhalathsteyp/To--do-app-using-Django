# Todo App - Django Project

A modern, feature-rich Todo application built with Django and Bootstrap 5.

## Features

✅ **Task Management**
- Create, Read, Update, Delete (CRUD) tasks
- Task priority levels (Low, Medium, High)
- Task status tracking (Pending, In Progress, Completed)
- Due date management
- Task descriptions

✅ **User Interface**
- Clean, modern Bootstrap 5 design
- Responsive layout for all devices
- Task statistics dashboard
- Pagination support
- Real-time task filtering
- Search functionality

✅ **Admin Panel**
- Django admin interface for management
- Task filtering and search
- Bulk operations support

## Project Structure

```
todo/
├── src/todo/                    # Project root
│   ├── manage.py               # Django management
│   ├── db.sqlite3              # Database
│   ├── todo/                   # Project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   ├── web/                    # Main app
│   │   ├── models.py           # Task model
│   │   ├── views.py            # Views (CBV)
│   │   ├── forms.py            # Forms
│   │   ├── urls.py             # URL routing
│   │   ├── admin.py            # Admin config
│   │   └── migrations/
│   ├── templates/
│   │   └── web/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── task_form.html
│   │       ├── task_detail.html
│   │       └── task_confirm_delete.html
│   └── static/
│       └── web/
│           ├── css/style.css
│           └── js/script.js
├── requirements.txt            # Dependencies
├── .gitignore                 # Git ignore
└── README.md                  # This file
```

## Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd todo
```

### 2. Create virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Navigate to project
```bash
cd src/todo
```

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Create superuser (admin)
```bash
python manage.py createsuperuser
```

### 7. Run development server
```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## Usage

### Access the Application
- **Home Page**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

### Features Usage

**Create a Task**
1. Click "New Task" button
2. Fill in the task details
3. Click "Save Task"

**Edit a Task**
1. Click the edit (pencil) icon next to the task
2. Update the information
3. Click "Save Task"

**View Task Details**
1. Click the view (eye) icon to see full details

**Delete a Task**
1. Click the delete (trash) icon
2. Confirm the deletion

**Filter Tasks**
- View statistics for Pending, In Progress, and Completed tasks
- Use pagination to navigate through tasks

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Task list view |
| GET | /task/create/ | Create task form |
| POST | /task/create/ | Create new task |
| GET | /task/<id>/ | Task detail view |
| GET | /task/<id>/edit/ | Edit task form |
| POST | /task/<id>/edit/ | Update task |
| GET | /task/<id>/delete/ | Delete confirmation |
| POST | /task/<id>/delete/ | Delete task |

## Models

### Task Model

| Field | Type | Description |
|-------|------|-------------|
| title | CharField | Task title (required) |
| description | TextField | Task description (optional) |
| status | CharField | Pending, In Progress, Completed |
| priority | CharField | Low, Medium, High |
| due_date | DateTimeField | Task deadline (optional) |
| created_at | DateTimeField | Creation timestamp |
| updated_at | DateTimeField | Last update timestamp |

## Keyboard Shortcuts

- **Ctrl/Cmd + N**: Create a new task
- **Escape**: Cancel current action

## JavaScript Features

The app includes custom JavaScript for:
- Form validation
- Task filtering by status
- Task search functionality
- Task statistics calculation
- Toast notifications
- Keyboard shortcuts

Available via `window.TodoApp`:
```javascript
TodoApp.filterTasksByStatus(status)  // Filter tasks
TodoApp.searchTasks(query)           // Search tasks
TodoApp.updateTaskStats()            // Get statistics
TodoApp.formatDate(date)             // Format dates
```

## Styling

The application uses:
- **Bootstrap 5**: Responsive grid and components
- **Font Awesome 6**: Icons
- **Custom CSS**: Modern gradients and animations
- **CSS Variables**: Easy customization

Colors:
- Primary: #667eea (Purple-Blue)
- Secondary: #764ba2 (Dark Purple)
- Success: #28a745 (Green)
- Warning: #ffc107 (Yellow)
- Danger: #dc3545 (Red)
- Info: #17a2b8 (Cyan)

## Configuration

### Settings.py Important Variables

```python
DEBUG = True                    # Set to False in production
ALLOWED_HOSTS = ['*']          # Specify domains in production
SECRET_KEY = '...'             # Change in production
DATABASES = {...}              # Database configuration
STATIC_URL = '/static/'         # Static files URL
MEDIA_URL = '/media/'           # Media files URL
```

## Production Deployment

Before deploying to production:

1. Set `DEBUG = False`
2. Update `ALLOWED_HOSTS` with actual domains
3. Change `SECRET_KEY` to a secure value
4. Update database configuration
5. Configure static and media files serving
6. Use environment variables for sensitive data
7. Enable HTTPS and security headers

## Testing

Run tests with:
```bash
python manage.py test
```

## Troubleshooting

### Migrations not applied
```bash
python manage.py makemigrations
python manage.py migrate
```

### Static files not loading
```bash
python manage.py collectstatic
```

### Database errors
```bash
# Reset database (DEV ONLY)
rm db.sqlite3
python manage.py migrate
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions, please create an issue in the repository.

## Author

Created with ❤️ by the Todo App Team

---

**Happy Task Management! 🚀**
