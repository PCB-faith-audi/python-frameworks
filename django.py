# A minimal Django project: 'Hello World' view.
from django.http import HttpResponse
from django.urls import path

def hello_world(request):
    return HttpResponse("Hello, Django World!")

urlpatterns = [
    path('', hello_world),
]