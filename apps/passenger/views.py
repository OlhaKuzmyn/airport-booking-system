from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response

from apps.passenger.models import Passenger
from apps.passenger.serializers import (
    PassengerDetailSerializer,
    PassengerIDSerializer,
    PassengerListSerializer
)


class PassengerViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAdminUser,)

    def get_serializer_class(self):
        if self.action == "retrieve":
            return PassengerDetailSerializer
        return PassengerListSerializer

    def get_queryset(self):
        if self.action == "retrieve":
            Passenger.objects.select_related("user")
        return Passenger.objects.all()

    @action(
        detail=True,
        methods=["post"],
        url_path="upload-document",
        permission_classes=(IsAuthenticated,),
        parser_classes=[MultiPartParser],
    )
    def upload_document(self, request, pk=None):
        passenger = self.get_object()
        serializer = PassengerIDSerializer(passenger, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
