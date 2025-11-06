from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics, status
from rest_framework.response import Response

from incident.models import Incident
from incident.serializers import IncidentSerializer, IncidentUpdateSerializer


class IncidentListCreateAPIView(generics.ListCreateAPIView):
    """
    View для создания клиента / получения списка инцидентов
    """
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
    filter_backends = (DjangoFilterBackend,)
    filterset_fields = ['status', ]


class IncidentRetrieveAPIView(generics.RetrieveAPIView):
    """
    View для получения инцидента по id
    """
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer


class IncidentStatusUpdateAPIView(generics.GenericAPIView):
    """
    View для обновления статуса инцидента
    """
    queryset = Incident.objects.all()
    serializer_class = IncidentUpdateSerializer

    def put(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        data = serializer.save()
        response_data = IncidentSerializer(data).data
        return Response(response_data, status=status.HTTP_200_OK)

