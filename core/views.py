# C:\Users\49mat\OneDrive\Desktop\django-test\core\views.py
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Django!")