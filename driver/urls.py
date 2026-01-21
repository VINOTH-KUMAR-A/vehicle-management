from django.urls import path
from . import views

urlpatterns = [
    path("",views.driver_create, name="driver_form"),
    path("list/",views.driver_list, name="driver_list"),
    path("update/<int:pk>/",views.driver_update, name="driver_update"),
    path("delete/<int:pk>/",views.driver_delete, name="driver_delete"),
    path("detail/<int:pk>/",views.driver_detail, name="driver_detail"),
]