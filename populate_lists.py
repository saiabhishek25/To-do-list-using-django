import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todolist.settings')
django.setup()

from todo.models import ToDoList

lists_to_create = ["Day 1", "Day 2", "Day 3"]

for title in lists_to_create:
    obj, created = ToDoList.objects.get_or_create(title=title)
    if created:
        print(f"Created list: {title}")
    else:
        print(f"List already exists: {title}")
