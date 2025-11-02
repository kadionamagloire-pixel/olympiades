from django.urls import path
from . import views

app_name = 'inscriptions'  # ← très important

urlpatterns = [
    path('', views.inscription_view, name='inscription'),
    path('confirmation/<int:candidat_id>/', views.confirmation_view, name='confirmation'),
]
