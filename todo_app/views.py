from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Todo
from .forms import TodoForm


def todo_list(request):
    items = Todo.objects.order_by('-created_at')
    total = items.count()
    resolved_count = items.filter(is_resolved=True).count()
    pending_count = total - resolved_count
    context = {
        'items': items,
        'total': total,
        'resolved_count': resolved_count,
        'pending_count': pending_count,
    }
    return render(request, 'todo_app/todo_list.html', context)


def todo_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo_app:todo_list')
    else:
        form = TodoForm()
    return render(request, 'todo_app/todo_form.html', {'form': form})


def todo_update(request, pk):
    item = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('todo_app:todo_list')
    else:
        form = TodoForm(instance=item)
    return render(request, 'todo_app/todo_form.html', {'form': form, 'item': item})


def todo_delete(request, pk):
    item = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('todo_app:todo_list')
    return render(request, 'todo_app/todo_confirm_delete.html', {'item': item})


def toggle_resolved(request, pk):
    item = get_object_or_404(Todo, pk=pk)
    item.is_resolved = not item.is_resolved
    item.save()
    return redirect('todo_app:todo_list')
from django.shortcuts import render

# Create your views here.
