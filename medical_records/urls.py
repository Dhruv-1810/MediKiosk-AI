from django.urls import path
from . import views

urlpatterns = [
    path('add/<str:patient_id>/', views.add_medical_history_view, name='add_medical_history'),
    path('visit/add/<str:patient_id>/', views.add_visit_view, name='add_visit'),
    path('visit/<str:patient_id>/<int:visit_id>/', views.visit_detail_view, name='visit_detail'),
]