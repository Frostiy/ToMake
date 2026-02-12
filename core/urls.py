
from django.contrib import admin
from django.contrib.auth import logout
from django.urls import path

from main.views import HomeView, TaskEdit, TaskDeleteView, TaskDelete, RegisterView, LoginView, logoutview

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', HomeView.as_view(), name='home'),

    path('task/<int:pk>/update/', TaskEdit, name='taskedit'),

    # path('task/delete/confirm/', TaskDelete, name='delete'),

    path('task/<int:pk>/delete/', TaskDeleteView, name='taskdelete'),

    path('register/', RegisterView.as_view(), name='register'),

    path('login/', LoginView.as_view(), name='login'),

    path('logout/', logoutview, name='logout')

]
