from django.urls import path
from . import views
app_name = 'reviews'
urlpatterns = [
    path('contract/<int:contract_pk>/review/', views.review_create, name='create'),
]
