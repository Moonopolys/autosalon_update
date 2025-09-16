from django.shortcuts import render
from django.contrib.auth import login, logout
from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import LoginForm, RegistrationForm

def user_login(request):
    if request.method == "POST":
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = LoginForm()

        context = {
            "form": form,
            "title": "Authentication"
        }
        return render(request, "auth/login.html", context)

def user_register(request):
    if request.method == "POST":
        form = RegistrationForm(data=request.POST)
        if form.is_valid():
            user = form.save()
            return redirect("login")
    else:
        form = RegistrationForm()

    context = {
        "form": form,
        "title": "Registration"
    }
    return render(request, "auth/register.html", context)