from django.contrib import admin
from todo.models import ToDoList, ToDoItem

admin.site.register(ToDoList)
admin.site.register(ToDoItem)
