from django.urls import path
from . import views
app_name = 'contracts'
urlpatterns = [
    path('', views.my_contracts, name='my_contracts'),
    path('<int:pk>/', views.contract_detail, name='detail'),
    path('<int:pk>/deliver/', views.contract_deliver, name='deliver'),
    path('<int:pk>/accept-delivery/', views.contract_accept_delivery, name='accept_delivery'),
    path('<int:pk>/reject-delivery/', views.contract_reject_delivery, name='reject_delivery'),
    path('<int:pk>/finish/',  views.contract_finish, name='finish'),
]
