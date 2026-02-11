from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def debug_view(request):
    return HttpResponse("Debug View: URLConf is working!")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('debug/', debug_view),
    path('', include('todo.urls')),
]