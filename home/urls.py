from django.urls import path
from . import views

urlpatterns = [
path('', views.index, name='home.index'),
path('about', views.about, name='home.about'),
]



#http://127.0.0.1:8000/
#http://127.0.0.1:8000/movies