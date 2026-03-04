from django.shortcuts import render
from .models import Article
def home(request):

    return render(request, 'base.html', {'my_pages':Article.objects.all()})
def about(request):
    me = "Więcej o mnie"
    return render(request, 'about.html', {'me': me})