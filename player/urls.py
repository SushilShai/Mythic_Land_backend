from django.urls import path
from .views import PlayerSaveView

urlpatterns = [
    path("save/", PlayerSaveView.as_view()),
]