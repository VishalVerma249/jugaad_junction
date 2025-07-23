from django.shortcuts import render
from explore.models import Jugaads
# Create your views here.
def home(request):
    trending_jugaad=Jugaads.objects.order_by("-jugaadpostTime")[:10]
    parameter={
        'jugaads':trending_jugaad
    }
    return render(request,"base.html",parameter)