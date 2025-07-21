from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from post.models import PostProblem


#======================Problems===================
@login_required
def postjugad(request):

    if request.method=="POST":
        title=request.POST.get('title')
        description=request.POST.get('description')
    

        #creating an object
        newProblem=PostProblem(
            title=title,
            description=description,
            user=request.user
        )
        newProblem.save()
        return redirect('explore')
    return render(request,"postjugad.html")
