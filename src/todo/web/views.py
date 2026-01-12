from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Task
from .forms import TaskForm


def task_list(request):
    """Display all tasks"""
    tasks = Task.objects.all()
    completed_count = Task.objects.filter(completed=True).count()
    pending_count = Task.objects.filter(completed=False).count()
    
    context = {
        'tasks': tasks,
        'completed_count': completed_count,
        'pending_count': pending_count,
        'form': TaskForm()
    }
    return render(request, 'web/home.html', context)


def add_task(request):
    """Add a new task"""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('web:home')
    return redirect('web:home')


def toggle_task(request, pk):
    """Toggle task completion status"""
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'status': 'success', 'completed': task.completed})
    return redirect('web:home')


def delete_task(request, pk):
    """Delete a task"""
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'status': 'success'})
    return redirect('web:home')


def clear_completed(request):
    """Delete all completed tasks"""
    Task.objects.filter(completed=True).delete()
    return redirect('web:home')