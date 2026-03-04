from django.contrib import admin
from fund.models import FundAC,Application
# Register your models here.


@admin.register(FundAC)
class FundAdmin(admin.ModelAdmin):
   
    list_display = ("fundname", "fundbasecurrencycode", "fundstatuscode","fundplatformcode","add_date", "add_user")
    list_filter = ('fundname', "fundplatformcode", "fundbasecurrencycode")
    filter_horizontal = ('applications',)
    def has_add_permission(self, request, obj=None):
        return False
    
    def has_change_permission(self, request, obj=None):
        return True
    
    def has_delete_permission(self, request, obj=None):
        return False

    def __unicode__(self):
        return self.name 
    
@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('zaisapplicationname',)

def get_queryset_choices_from_queryset(modeladmin, request, queryset):
    # in that case we'll simply get only IDs
    queryset_choices = list(queryset.values_list('pk', flat=True))

    print('queryset_choices', queryset_choices)

    modeladmin.message_user(
        request,
        '[get_queryset_choices_from_queryset] Your choices --> {queryset_choices} and its count --> {queryset_choices_count}'.format(
            queryset_choices=queryset_choices,
            queryset_choices_count=queryset.count(),
        ) 
    )


get_queryset_choices_from_queryset.short_description = 'get_queryset_choices_from_queryset'
# register admin action
admin.site.add_action(get_queryset_choices_from_queryset)
