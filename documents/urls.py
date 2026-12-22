from django.urls import path
from . import views

urlpatterns = [
    path('upload/<str:patient_id>/', views.upload_document_view, name='upload_document'),
    path('view/<str:patient_id>/<int:document_id>/', views.view_document_pdf, name='view_document_pdf'),
    path('delete/<str:patient_id>/<int:document_id>/', views.delete_document_view, name='delete_document'),
]