from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.ticket.views import TicketListDetailView

router = DefaultRouter()
router.register("tickets", TicketListDetailView, basename="Ticket")

urlpatterns = [
    path("", include(router.urls)),
]
