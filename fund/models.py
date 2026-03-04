from django.db import models
from datetime import datetime 
from django.contrib import admin
from django.utils.html import format_html

# Create your models here.
CURRENCYCODE_CHOICES = [
    ('USD','USD'),
    ('EUR','EUR'),
    ('GBP','GBP'),
    ('JPY','JPY')
]
NAVCYCLECODE_CHOICES = [ 
('DAY ','Daily'),
('MON ', 'Monthly'),
('QUAR','Quarterly'),
('WEEK','Weekly')]

FUNDTYPECODE_CHOICES = [
('CLO','CLO'),
('HEDGE','HEDGE'),
('MATRX','MATRIX'),
('MUT','MUTUAL'),
('PREQ','Private Equity'),
('REIT','REIT'),
('ZING','ZING')]

STATUSCODE_CHOICES =[
    ('ACTIV','Active'),
    ('CLOSE','Close')
    ]

FundPlatformcode_CHOICES =[
    ('CDO ',	'CDO and ABS Vehicles'),
    ('CLO ', 'CLO Funds'),
    ('DEMO','ZS Demo'),
    ("EFS ","Equity Funds (As Servicer)"),
    ("MHF ","Matrix and Hedge Funds"),
    ("REF","Real Estate Funds"),
    ("SMMF","Separate Mandates and Mutual Funds")
    ]
class Application(models.Model):
    zaisapplicationcode = models.CharField(max_length=5, help_text = 'Zais Application Code')
    zaisapplicationname = models.CharField(max_length=200, help_text = 'Enter Applications where fund is visible' )
   
    class Meta:
        ordering = ["zaisapplicationname"]

    def __str__(self):
        return self.zaisapplicationname
    
class FundAC(models.Model):
    fundname = models.CharField(max_length=500)
    funddisplayname = models.CharField(max_length=500)
    fundbasecurrencycode = models.CharField(max_length=20,choices =CURRENCYCODE_CHOICES,default='USD')
    fundstatuscode = models.CharField(max_length =20,choices = STATUSCODE_CHOICES,default='ACTIV')
    fundplatformcode = models.CharField(max_length=50, choices = FundPlatformcode_CHOICES,default = 'EFS', null=True)
    navcyclecode = models.CharField(max_length = 50,choices = NAVCYCLECODE_CHOICES,default='MON')
    #application = models.ManyToManyField(Application, through= "Fund_Application", through_fields=("Fund","Application"))
    #application = models.ManyToManyField(Application, help_text ='Select applications to list the fund',blank=True, related_name="Funds")
    fundtypecode = models.CharField(max_length = 50,choices = FUNDTYPECODE_CHOICES,default='CLO',null=True)
    referencefundid = models.SmallIntegerField(default=0,null=True)
    add_date = models.DateField(default=datetime.now)
    add_user =models.CharField(max_length=200)
    applications= models.ManyToManyField (Application, blank=True)

    class Meta:
        ordering = ["fundname"]

    def __str__(self):
        return self.fundname
    
   



 