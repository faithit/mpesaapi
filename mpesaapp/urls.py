from django.urls import path
from . import views
urlpatterns=[
    path('',views.index,name='index'),
    path('pay/',views.pay,name='pay'),
    path('lipa/',views.lipa_na_mpesa_online,name='lipa'),
    path('callback/',views.callback,name='callback')
]