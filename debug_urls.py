import os
import django
from django.urls import resolve, reverse

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todolist.settings')
django.setup()

try:
    print("Attempting to resolve '/'...")
    match = resolve('/')
    print(f"Successfully resolved '/': {match.view_name}")
except Exception as e:
    print(f"Failed to resolve '/': {e}")

try:
    print("Attempting to resolve '/debug/'...")
    match = resolve('/debug/')
    print(f"Successfully resolved '/debug/': {match.view_name}")
except Exception as e:
    print(f"Failed to resolve '/debug/': {e}")
