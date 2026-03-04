from django.shortcuts import render
from fund.models import FundAC,Application

# Create your views here.
# def home(request):
#  return render(request, "fund/home.html",{})

def fund_index(request):
    
    funds= FundAC.objects.all()
    application = Application.objects.all(
        
    )
    

    context = {
        "funds": funds  ,
        "application":application
    }
    return render(request,"fund/fund_index.html",context)

def fund_detail(request,pk):
    fund = FundAC.objects.get(pk=pk)
    application = Application.objects.get(pk=pk)                               
    context = {
        "fund" :fund,
        "platform" : fund.fundplatformcode   
    }
    return render(request, "fund/fund_detail.html",context)

def fund_list(request):
    context = {'fund_list' : FundAC.objects.all()}
    return render(request, 'fund/fund_list.html',context)