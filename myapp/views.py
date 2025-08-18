from django.shortcuts import render
from .models import *
# Create your views here.
def Homepage(request):
    home = HomeModel.objects.all()
    about = AboutModel.objects.all()
    service = ServiceModel.objects.all()
    portfolio = PortfolioModel.objects.all() 
    resume = ResumeModel.objects.all()
    price = PriceModel.objects.all()
    blog = BlogModel.objects.all()
    contex = {
        'home' :home,
        'about' :about,
        'service' :service,
        'portfolio' :portfolio,
        'resume' :resume,
        'price' :price,
        'blog' :blog
    }
    return render(request, 'index.html' , contex)