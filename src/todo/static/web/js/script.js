// Todo App JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips if needed
    initializeEventListeners();
    console.log('Todo app loaded and ready');
});

// Initialize event listeners for dynamic functionality
function initializeEventListeners() {
    // Add keyboard support for forms
    const taskInput = document.querySelector('input[name="title"]');
    if (taskInput) {
        taskInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                this.form.submit();
            }
        });
    }

    // Smooth form submissions
    const forms = document.querySelectorAll('form[method="post"]');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            // Optional: Add loading state
            const buttons = this.querySelectorAll('button[type="submit"]');
            buttons.forEach(btn => {
                btn.disabled = true;
                btn.style.opacity = '0.6';
            });
        });
    });
}

// Helper function to toggle task completion
function toggleTask(pk, event) {
    event.preventDefault();
    const form = event.target.closest('form');
    
    fetch(form.action, {
        method: 'POST',
        headers: {
            'X-CSRFToken': getCookie('csrftoken'),
            'X-Requested-With': 'XMLHttpRequest'
        },
        body: new FormData(form)
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            location.reload();
        }
    })
    .catch(error => console.error('Error:', error));
}

// Helper function to delete task
function deleteTask(pk, event) {
    event.preventDefault();
    if (confirm('Are you sure you want to delete this task?')) {
        const form = event.target.closest('form');
        
        fetch(form.action, {
            method: 'POST',
            headers: {
                'X-CSRFToken': getCookie('csrftoken'),
                'X-Requested-With': 'XMLHttpRequest'
            },
            body: new FormData(form)
        })
        .then(response => response.json())
        .then(data => {
            if (data.status === 'success') {
                location.reload();
            }
        })
        .catch(error => console.error('Error:', error));
    }
}

// Helper function to get CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Auto-focus on task input
window.addEventListener('load', function() {
    const taskInput = document.querySelector('input[name="title"]');
    if (taskInput) {
        taskInput.focus();
    }
});
