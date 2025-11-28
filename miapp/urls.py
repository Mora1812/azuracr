from django.urls import path
from . import views
urlpatterns = [
    path ("index/", views.poema,name="primero"),
    path ("pagina/", views.anime,name="segundo"),
]
