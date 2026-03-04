from django.urls import path
from counterparty import views

urlpatterns = [
    path("", views.counterparty_index, name="counterparty_index"),
    path("<int:pk>/", views.counterparty_detail, name="counterparty_detail"),
    path("counterparty_list/", views.counterparty_list, name ="counterparty_list"),
]