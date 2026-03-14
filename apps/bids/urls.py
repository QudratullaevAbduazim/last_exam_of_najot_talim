from django.urls import path
from . import views

app_name = 'bids'

urlpatterns = [
    path('project/<int:project_pk>/bid/', views.bid_create, name='create'),
    path('<int:bid_pk>/accept/', views.bid_accept, name='accept'),
    path('<int:bid_pk>/delete/', views.bid_delete, name='delete'),
]
