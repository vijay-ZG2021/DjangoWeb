from django.contrib import admin

# Register your models here.
 
from counterparty.models import Counterparty

# Register your models here.

class CounterpartyAdmin(admin.ModelAdmin):
    list_display = ('counterpartyname',"location","roles", "settlementmethod", "dtcaccountno","physicalaccountno","add_date", "add_user")
    list_filter = ('counterpartyname', "settlementmethod", "dtcaccountno","physicalaccountno","location","roles","add_date", "add_user")
    
    def has_add_permission(self, request, obj=None):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False
    
    def __unicode__(self):
        return self.name

admin.site.register(Counterparty,CounterpartyAdmin)