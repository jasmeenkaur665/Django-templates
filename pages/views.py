from django.shortcuts import render
from datetime import datetime

def home(request):
    context = {
        "username": "Jasmeen",
        "time": datetime.now(),
        "fruits": ["Apple", "Mango", "Banana"],
    }
    return render(request, "home.html", context)

def about(request):
    company = {
        "name": "OrderEase",
        "year": 2025,
        "tags": ["Python", "Django", "Templates"]
    }
    return render(request, "about.html", {"company": company})

