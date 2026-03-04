from django.db import models
from datetime import datetime 

SETTLEMENTMETHOD_CHOICES =[
    ('DTC',	'DTC'),
    ('EUROCLEAR', 'Euroclear'),
    ('CLEARSTREAM','Clearstream'),
    ('CEDEL','Cedel'),
    ('PHYSICAL','Physical'),
    ('OTHERS','Others')    
]
PHYSICAL_CHOICES = [
    ('YES','yes'),
    ('NO','No')
]
LOCATION_CHOICES = [
    ('LONDON','London'),
    ('US','US')    
]
ROLES_CHOICES =[
    ('Broker',	'Broker'),
    ('CCP', 'CCP'),
    ('Executing Broker','Executing Broker'),
    ('FCM','FCM'),
    ('FCM-Futures','FCM-Futures'),
    ('ISDA','ISDA'),
    ('Leveraged Loans','Leveraged Loans'),
    ('MRA','MRA')
]

# Create your models here.
class Counterparty(models.Model):
    counterpartyname = models.CharField(max_length=500,default='CPNAME')
    settlementmethod = models.CharField(max_length=500,choices =  SETTLEMENTMETHOD_CHOICES,default='DTC',null=True)
    location = models.CharField(max_length=50,choices=LOCATION_CHOICES,default='US',blank=True,null=True)
    roles = models.CharField(max_length=100,choices=ROLES_CHOICES,default='Broker',blank=True,null=True)
    dtcaccountno = models.CharField(max_length=100,blank=True,null=True)
    euroclearaccountno = models.CharField(max_length=100,blank=True,null=True)
    clearstreamsaccountno = models.CharField(max_length=100,blank=True,null=True)
    cedelaccountno = models.CharField(max_length=100,blank=True,null=True)
    othersaccountno = models.CharField(max_length=500,blank=True,null=True)
    counterpartystatus= models.BooleanField(default=True)
    otherdetails = models.CharField(max_length=500,blank=True,default='',null=True)
    isprimebroker = models.BooleanField(default=False)
    physicalaccountno = models.CharField(max_length=50,choices = PHYSICAL_CHOICES,default='No',null=True,blank=True)
    add_date = models.DateField(default=datetime.now)
    add_user =models.CharField(max_length=200,default='',null=True)