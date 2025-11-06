from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Agent, Product, Inventory

def home(request):
    return render(request, 'inventory_app/home.html')

@login_required(login_url='/auth/login/')
def agent_list(request):
    agents = Agent.objects.all()
    return render(request, 'inventory_app/agents.html', {'agents': agents})

@login_required(login_url='/auth/login/')
def product_list(request):
    products = Product.objects.all()
    return render(request, 'inventory_app/products.html', {'products': products})

@login_required(login_url='/auth/login/')
def inventory_list(request):
    inventory = Inventory.objects.all()
    return render(request, 'inventory_app/inventory.html', {'inventory': inventory})
