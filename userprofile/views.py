from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from explore.models import Jugaads
from post.models import PostProblem

# Create your views here.
@login_required
def profile(request):
    user = request.user
    problems = PostProblem.objects.filter(user=user)
    context = {
        "user": user,
        "problems": problems
    }
    return render(request, "profile.html", context)

