from django.shortcuts import render
from django.contrib.auth.models import User
from django.db.models import Count
from django.shortcuts import render
from explore.models import Jugaads  



# Create your views here.
def leaderboard(request):
    leader=User.objects.annotate(
        jugaad_count=Count('jugaads')
    ).order_by('-jugaad_count')[:10]#mene yaha ek user ke database me jugaad_count add kiya he jisme kitne jugaad user ne post kiye he vo likh ke ayege 
    parameter={
        "leader":leader
    }
    return render(request,"leaderboard.html",parameter)

