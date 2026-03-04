from django.contrib import admin
from tabfund.models import Master,Application
from django.http import HttpResponseRedirect
from .models import Master
from .views import update_fund_application 

# Register your models here.
@admin.action(description= 'Update application')
def update_application(modeladmin,request,queryset):
    for fund in queryset:
        update_fund_application(request,fund.referencefundid,'ZREC')
    return HttpResponseRedirect(request.get_full_path())

@admin.register(Master)
class masteradmin(admin.ModelAdmin):
    list_display = ('fundname','fundstatuscode','fundbasecurrencycode','fundplatformcode','fundtypecode','referencefundid')
    list_filter = ('fundname', "fundtypecode", "fundbasecurrencycode")
    filter_horizontal = ('applications',)
    actions = [update_application]

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display= ('zaisapplicationname',)

 

