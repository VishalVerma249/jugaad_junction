from django.shortcuts import render,redirect
from post.models import PostProblem
# Create your views here.
def postjugad(request):

    if request.method=="POST":
        title=request.POST.get('title')
        description=request.POST.get('description')
    

        #creating an object
        newProblem=PostProblem(
            title=title,
            description=description
        )
        newProblem.save()
        return redirect('explore')
    return render(request,"postjugad.html")
