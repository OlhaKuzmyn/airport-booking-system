from rest_framework import mixins, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from apps.booking.views import BookingPagination
from apps.ticket.models import Ticket
from apps.ticket.serializers import TicketSerializer


class TicketListDetailView(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = Ticket.objects.select_related("passenger", "booking").prefetch_related("flights")
    serializer_class = TicketSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    pagination_class = BookingPagination
