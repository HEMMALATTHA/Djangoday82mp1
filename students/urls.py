from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student, name='add_student'),
    path('cards/', views.view_cards, name='view_cards'),
]
