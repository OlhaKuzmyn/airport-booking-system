from django.db import transaction
from django.utils import timezone
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated

from apps.booking.models import Booking
from apps.booking.serializers import BookingSerializer, BookingListSerializer, BookingDetailSerializer, \
    BookingUpdateSerializer


class BookingPagination(PageNumberPagination):
    page_size = 5
    max_page_size = 10
    page_size_query_param = "page_size"


class BookingViewSet(viewsets.ModelViewSet):
    http_method_names = ["get", "post", "patch", "delete", "head", "options"]
    permission_classes = (IsAuthenticated,)
    pagination_class = BookingPagination

    def get_serializer_class(self):
        if self.action == "list":
            return BookingListSerializer
        if self.action == "retrieve":
            return BookingDetailSerializer
        if self.action == "partial_update":
            return BookingUpdateSerializer
        return BookingSerializer

    @transaction.atomic
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def get_queryset(self):
        past_booking = self.request.query_params.get("past_booking", None)
        queryset = Booking.objects.select_related(
                "user",
            )
        if past_booking:
            queryset = queryset.filter(flights__departure_date_time__lt=timezone.now())
        else:
            queryset = queryset.filter(flights__departure_date_time__gte=timezone.now())

        if self.action == "retrieve":
            queryset = queryset.prefetch_related(
                "flights", "passengers", "tickets"
            )
        return queryset.filter(user=self.request.user)
