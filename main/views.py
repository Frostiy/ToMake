from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View

from .models import *
class HomeView(LoginRequiredMixin, View):
    login_url = 'login'
    def get(self, request):
        tasks = Task.objects.filter(user=request.user)
        columns = ["Not Started", "In Progress", "Completed"]

        context = {
            'tasks': tasks,
            'columns': columns
        }
        return render(request, 'index.html', context)

    def post(self, request):
        if request.user.is_authenticated:
            Task.objects.create(
                title=request.POST['title'],
                details=request.POST['details'],
                status=request.POST['status'],
                deadline=request.POST.get['deadline'] if request.POST.get('deadline') else None,
                user=request.user,

            )
            return redirect('home')
        else:
            return redirect('login')
def TaskEdit(request, pk):
    if request.user.is_authenticated:
        task = get_object_or_404(Task, pk=pk)

        context = {
            'task': task
        }

        if request.method == 'POST':
            task.title = request.POST.get('title')
            task.details = request.POST.get('details')
            task.status = request.POST.get('status')
            task.save()
            return redirect('home')
        return render(request, 'edit.html', context)
    else:
        return redirect('login')

def TaskDeleteView(request, pk):
    if request.user.is_authenticated:
        task = Task.objects.get(id=pk)
        task.delete()
        return redirect('home')
    else:
        return redirect('login')

def TaskDelete(request):
    return render(request, 'delete.html')

class RegisterView(View):
    def get(self, request):
        return render(request, 'register.html')

    def post(self, request):
        if request.POST.get('password') == request.POST.get('password-repeat'):
            if request.POST.get('username') not in User.objects.values_list('username', flat=True):
                user = User.objects.create_user(
                    username=request.POST['username'],
                    password=request.POST['password'],
                )
                login(request, user)
                return redirect('home')
            return redirect('login')
        return redirect('register')

class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password'],
        )

        if user:
            login(request, user)
            return redirect('home')
        return redirect('login')

def logoutview(request):
    logout(request)
    return redirect('login')