from django.urls import path

from incident.views import IncidentListCreateAPIView, IncidentRetrieveAPIView, IncidentStatusUpdateAPIView

urlpatterns = [
    path('incidents/', IncidentListCreateAPIView.as_view(), name='incident-list-create'),
    path('incidents/<int:pk>/', IncidentRetrieveAPIView.as_view(), name='incident-retrieve'),
    path('incidents/<int:pk>/status/', IncidentStatusUpdateAPIView.as_view(), name='incident-update-status'),
]