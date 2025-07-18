from django.shortcuts import render ,redirect
from django.contrib.auth.models import User
from django.contrib import auth,messages
from django.contrib.auth.decorators import login_required


# Create your views here.
#=========login===========
def login_user(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=auth.authenticate(request,username=username,password=password)
        if user is not None:
            auth.login(request,user)
            return redirect("home")
        messages.error(request,"bhai pehle jugaadi duniya ka adharcard to bana  !")
        return render(request,"register.html")
    return render(request,"login.html")
#===============logout===========
@login_required
def logout_user(request):
    auth.logout(request)

    return redirect("home")