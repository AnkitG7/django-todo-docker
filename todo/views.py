from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Todo
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


# Create your views here.
def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request,user)
        return redirect("todo_list")
    return render(request,'todo/register.html',{'form':form})

@login_required
def todo_list(request):
    query = request.GET.get("q")
    todos = Todo.objects.filter(user=request.user)

    if query:
        todos = todos.filter(title__icontains=query)

    return render(request,'todo/todo_list.html',{'todos':todos})

@login_required
def add_todo(request):
    if request.method == "POST":
        Todo.objects.create(
            user = request.user,
            title = request.POST['title'],
            description = request.POST['description'],
            priority = request.POST['priority'],
            due_date = request.POST['due_date']
        )
        return redirect('todo_list')
    return render(request,'todo/todo_form.html')

@login_required
def update_todo(request, pk):
    todo = get_object_or_404(Todo,pk=pk,user=request.user)
    if request.method == "POST":
        todo.title = request.POST['title']
        todo.description = request.POST['description']
        todo.priority = request.POST['priority']
        todo.completed = 'completed' in request.POST
        todo.save()
        return redirect('todo_list')
    return render(request,'todo/todo_form.html',{'todo':todo})

@login_required
def delete_todo(request,pk):
    todo = get_object_or_404(Todo,pk=pk,user=request.user)
    todo.delete()
    return redirect('todo_list')

