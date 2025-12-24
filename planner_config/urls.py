from django.contrib import admin
from django.urls import path
from todo_list import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
]