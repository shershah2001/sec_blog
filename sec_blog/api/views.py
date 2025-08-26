from django.shortcuts import render

# Create your views here.

def home_view(request):
    return render(request,'api/index.html')

def contact_view(request):
    return render(request,'api/contact.html')

def category_view(request):
    return render(request,'api/category.html')
    
    