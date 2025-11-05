from django.urls import path
from . import views
urlpatterns = [ 
    path("home/",views.saludo, name = "vistaPrincipal"),
    path("pestaña4/",views.cosa, name="mt"),
    path("pestaña2/",views.golVista, name ="gol"),
    path("pestaña3/",views.freeVista, name="free"),
    path("principal/",views.primeraVista, name = "vistaSecundaria"),
]