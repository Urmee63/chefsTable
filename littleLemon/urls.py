from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name = 'home'),
    path('menu/', views.menu, name = 'menu'),
    path('httpdetails/', views.httpdetails, name = 'httpdetails'),
    path('fullmenu/<str:dish>', views.menuitems),
    path('fullmenu/', views.fullmenu)

]
