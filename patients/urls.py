from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_patient_view, name='register_patient'),
    path('detail/<str:patient_id>/', views.patient_detail_view, name='patient_detail'),
    path('id-card/<str:patient_id>/', views.patient_id_card_view, name='patient_id_card'),
]