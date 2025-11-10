from django.urls import path
from Functionalapp.views import Function,Functionshow,Functiondelete,Functionedit,Functionupdate

urlpatterns = [
    path('',Function,name='function'),
    path('functionshow',Functionshow,name='functionshow'),
    path('functiondelete/<int:SrNo>/',Functiondelete,name='functiondelete'),
    path('functionedit/<int:SrNo>/',Functionedit,name='functionedit'),
    path('functionupdate/<int:SrNo>/',Functionupdate,name='functionupdate')
]