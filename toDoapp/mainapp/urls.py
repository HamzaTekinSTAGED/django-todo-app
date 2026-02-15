from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('todolists/', views.toDoListView, name='todolist-view'),
    path('todolist/<int:list_id>/', views.todolist_detail, name='todolist-detail'),
    path('create/', views.create, name='create'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]