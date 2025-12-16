from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('persona/', views.get_persona_random),
    path('personas/', views.get_personas),
    path('token/', TokenObtainPairView.as_view()),
]