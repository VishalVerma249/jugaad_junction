from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages

# Create your views here.
#============sighup==========
def signup(request):
    if request.method =="POST":
        username=request.POST.get("username")
        email=request.POST.get("email")
        password=request.POST.get("password")
        confirm_password=request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request,"Password to  match ,kya jugadi banega re tuu!")
            return render( request,"register.html")
        
        new_user = User.objects.create(
            username=username,
            email=email
        )
        new_user.set_password(password)
        new_user.save()
        return redirect("home")
        
    return render(request,"register.html")