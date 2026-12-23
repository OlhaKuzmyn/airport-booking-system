from rest_framework import serializers

from apps.flight.serializers import FlightBookingSerializer
from apps.passenger.serializers import PassengerNameSerializer
from apps.ticket.models import Ticket


class TicketSerializer(serializers.ModelSerializer):
    passenger = PassengerNameSerializer(read_only=True)
    outbound_flights = FlightBookingSerializer(read_only=True, many=True)
    inbound_flights = FlightBookingSerializer(read_only=True, many=True)

    class Meta:
        model = Ticket
        fields = (
            "id", "passenger", "outbound_flights",
            "inbound_flights", "booking"
        )
