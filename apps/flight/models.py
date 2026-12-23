from django.db import models
from django.utils import timezone

from apps.aircraft.models import Aircraft
from apps.airline.models import Airline
from apps.airport.models import Airport


class FlightNumber(models.Model):
    number = models.CharField(max_length=5)
    origin_airport = models.ForeignKey(
        Airport,
        on_delete=models.SET_NULL,
        null=True,
        related_name="departing_flights"
    )
    destination_airport = models.ForeignKey(
        Airport,
        on_delete=models.SET_NULL,
        null=True,
        related_name="arriving_flights"
    )
    airline = models.ForeignKey(
        Airline,
        on_delete=models.CASCADE,
        related_name="flights"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["number", "airline"],
                name="unique_flight_airline_number"
            )
        ]


class Flight(models.Model):
    flight_number = models.ForeignKey(
        FlightNumber,
        on_delete=models.CASCADE,
        related_name="flights"
    )
    aircraft = models.ForeignKey(
        Aircraft,
        on_delete=models.SET_NULL,
        null=True,
        related_name="flights"
    )
    departure_date_time = models.DateTimeField()
    arrival_date_time = models.DateTimeField()


    def __str__(self):
        return f"{self.flight_number.airline.code} {self.flight_number.number}"


    @property
    def current_availability(self):
        valid_tickets = self.tickets.filter(valid=True)
        return self.aircraft.aircraft_type.capacity - valid_tickets.count()

    @property
    def duration(self):
        rough_duration = self.arrival_date_time - self.departure_date_time
        duration_sec = int(rough_duration.total_seconds())
        return f"{round((duration_sec/60)/60)}:{int((duration_sec/60)%60)}"

    @property
    def past_flight(self):
        return self.departure_date_time < timezone.now()

    class Meta:
        ordering = ["departure_date_time"]
        constraints = [
            models.UniqueConstraint(
                name="unique_flight_departure_date_time",
                fields=[
                    "flight_number", "departure_date_time", "arrival_date_time"
                ],
            )
        ]
