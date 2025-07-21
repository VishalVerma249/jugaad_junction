from django.shortcuts import render,redirect,get_object_or_404
from post.models import PostProblem
from explore.models import Jugaads
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

# Create your views here.
#========================read=======================
@login_required
def explore(request):
    problems=PostProblem.objects.all().order_by('-date')
    return render(request,"explore.html",{'problems':problems})
def postsolution(request,problem_id):
    problem=get_object_or_404(PostProblem,id=problem_id)
    if request.method=="POST":
       content= request.POST.get("solution")
       if content:
            Jugaads.objects.create(
                problem=problem,
                content=content,
                user=request.user,
                problem_id=problem.id
                )
            messages.success(request,"✅ 🫡 Thank you bhai juggad btane ke liye.")
    return redirect('explore')

#===============================delete problem===========================
def delete_problem(request,problem_id):
        problem = get_object_or_404(PostProblem, id=problem_id)
        problem.delete()
        messages.success(request, "Problem successfully deleted!")
        return redirect('explore')
#========================update problem===================================
def update_problem(request,problem_id):
      problem =PostProblem.objects.get(id=problem_id)

      if request.method=="POST":
            title=request.POST.get('title')
            description=request.POST.get('description')

            problem.title = title
            problem.description = description
            problem.save()

            messages.success(request, "✅ Problem updated successfully!")
            return redirect("explore")

      parameter ={
            'problem':problem
      }
      return render(request, "postjugad.html",parameter)