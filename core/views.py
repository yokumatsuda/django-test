# C:\Users\49mat\OneDrive\Desktop\django-test\core\views.py
from django.shortcuts import render

def home(request):
    return render(request, 'core/index.html')

from django.shortcuts import render


def add(a, b):
    return a + b


def home(request):
    result = add(2, 3)
    print(f"add(2, 3) の結果: {result}")
    return render(request, 'core/index.html', {'result': result})