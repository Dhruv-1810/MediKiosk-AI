from django.urls import path
from . import views

urlpatterns = [
    path('generate/<str:patient_id>/', views.generate_patient_summary_view, name='generate_patient_summary'),
    path('review/<int:summary_id>/', views.review_ai_summary_view, name='review_ai_summary'),
    path('verify/<int:summary_id>/', views.verify_ai_summary_view, name='verify_ai_summary'),
]