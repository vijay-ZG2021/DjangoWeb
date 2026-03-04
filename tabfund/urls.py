from django.contrib import admin
from django.urls import path,include
from tabfund import views
 
urlpatterns = [
    path("", views.fund_index, name="fund_index"),
    path("<int:pk>/", views.fund_detail, name="fund_detail"),
    path("list/", views.fund_list, name ="fund_list"),
]