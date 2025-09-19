from django.urls import path
from . import views

urlpatterns = [
    # path('',views.signup,name='signup'),
    # path('login',views.login,name='login'),
    path('',views.landing,name='landing'),
    path('biriyani/',views.biriyani,name='biriyani'),
    path('chat/',views.chat,name='chat'),
    path('curry/',views.curry,name='curry'),
    path('friedrice/',views.friedrice,name='friedrice'),
    path('grill/',views.grill,name='grill'),
    path('idlidosa/',views.idlidosa,name='idlidosa'),
    path('noodles/',views.noodles,name='noodles'),
    path('parotta/',views.parotta,name='parotta'),
    path('variety/',views.variety,name='variety'),
]