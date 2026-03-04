from django.shortcuts import render
from counterparty.models import Counterparty

# Create your views here.
# def home(request):
#  return render(request, "fund/home.html",{})

def counterparty_index(request):
    
    cps= Counterparty.objects.all()
        
    context = {
        "counterparties": cps       
    }
    return render(request,"counterparty/counterparty_index.html",context)

def counterparty_detail(request,pk):
    cp = Counterparty.objects.get(pk=pk)
                                   
    context = {
        "counterparty" :cp   
    }
    return render(request, "counterparty/counterparty_detail.html",context)

def counterparty_list(request):
    context = {'counterparty_list' : Counterparty.objects.all()}
    return render(request, 'counterparty/counterparty_list.html',context)