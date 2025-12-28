# todo/urls.py
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('',views.todo_list,name='todo_list'),
    path('add/',views.add_todo,name='add_todo'),
    path('edit/<int:pk>/',views.update_todo,name='update_todo'),
    path('delete/<int:pk>/',views.delete_todo,name='delete_todo'),
    path('register/',views.register,name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
]
##################################
# from django.contrib.auth import views as auth_views
#
# urlpatterns += [
#     path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
# ]
