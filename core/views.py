from django.contrib.auth.decorators import login_required

from django.shortcuts import render, redirect
from .models import Worker

def home(request):
    return render(request, "index.html")

@login_required(login_url="/login/")
def worker_register(request):
    if request.method == "POST":
        Worker.objects.create(
            name=request.POST.get("name"),
            mobile=request.POST.get("mobile"),
            skill=request.POST.get("skill"),
            location=request.POST.get("location")
        )
        return redirect("/")
    return render(request, "worker_register.html")

@login_required(login_url="/login/")
def worker_list(request):
    workers = Worker.objects.all()
    return render(request, "worker_list.html", {"workers": workers})

from .models import Contractor

@login_required(login_url="/login/")
def contractor_register(request):
    if request.method == "POST":
        Contractor.objects.create(
            name=request.POST.get("name"),
            company=request.POST.get("company"),
            mobile=request.POST.get("mobile"),
            location=request.POST.get("location"),
            workers_required=request.POST.get("workers_required")
        )
        return redirect("/")
    return render(request, "contractor_register.html")

@login_required(login_url="/login/")
def contractor_list(request):
    contractors = Contractor.objects.all()
    return render(request, "contractor_list.html", {"contractors": contractors})

from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

def signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("/")
    return render(request, "signup.html", {"form": form})

def user_login(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("/")
    return render(request, "login.html", {"form": form})

def user_logout(request):
    logout(request)
    return redirect("/")
