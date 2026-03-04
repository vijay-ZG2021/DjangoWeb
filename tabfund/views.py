from django.shortcuts import render
from tabfund.models import Master,Application
from django.db import  connection, DatabaseError
from django.contrib import messages
import pyodbc
import pandas as pd
from django.http import HttpResponse


# Create your views here.
def fund_index(request):   
    funds= Master.objects.all()
    application = Application.objects.all()
    context = {
        "funds": funds  ,
        "application":application
    }
    return render(request,"fund/fund_index.html",context)

def fund_detail(request,pk):
    fund = Master.objects.get(pk=pk)
    context = {
        "fund" :fund         
    }
    return render(request, "fund/fund_detail.html",context)

def fund_list(request):
     fund = Master.objects.all()
     application =  Application.objects.all()
    

     context = {
        "fund_list" :fund,
        "application" : application
        }
     return render(request, 'fund/fund_list.html',context)

def update_fund_application(request,fundid,zaisapplicationcode):
    try:
        cursor = connection.cursor()
        cursor.execute("EXEC dbo.createZaisApplicationMap @fund_id=" + str(fundid) + ", @zais_application_code='" + zaisapplicationcode + "'")
        messages.info(request,'you have entered  '+str(fundid) +'-' + str(zaisapplicationcode))
    except DatabaseError as e:
        print(f"Database erorr occured: {e}")
    finally:
        cursor.close()
        connection.close()

def export_excel_file(request):
    df= pd.read_excel("excel_filename.xlsx")

    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = f'attachment; filename=excel_filename.xlsx'
    df.to_excel(response,index=False)
    return response 
