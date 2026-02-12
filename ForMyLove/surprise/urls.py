from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('timeline/', views.timeline),
    path('memory/', views.memory),
    path('letter/', views.letter),
    path('future/', views.future),
    path('quiz/', views.quiz),
]