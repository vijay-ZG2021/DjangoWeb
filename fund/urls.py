#fund/urls.py

from django.urls import path
from fund import views

urlpatterns = [
    path("", views.fund_index, name="fund_index"),
    path("<int:pk>/", views.fund_detail, name="fund_detail"),
    path("fund_list/", views.fund_list, name ="fund_list"),
]