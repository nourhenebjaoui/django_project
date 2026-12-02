from django.urls import path
from .views import home, ListSpecialitiesView, detailSpeciality

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('specialities/', ListSpecialitiesView.as_view(), name='listeSpecialities'),
    path('specialities/<int:id>/', detailSpeciality, name='detailSpeciality'),
]