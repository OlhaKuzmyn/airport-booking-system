from rest_framework import serializers

from apps.passenger.models import Passenger


class PassengerListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Passenger
        fields = ("id", "first_name", "last_name",)


class PassengerSerializer(serializers.ModelSerializer):
    date_of_birth = serializers.DateField(required=False)

    class Meta:
        model = Passenger
        fields = ("id", "first_name", "last_name", "date_of_birth", "id_document")


class PassengerDetailSerializer(PassengerSerializer):
    user_email = serializers.EmailField(
        source="user.email", read_only=True
    )

    class Meta:
        model = Passenger
        fields = (
            "id", "first_name", "last_name",
            "date_of_birth", "user_email", "id_document"
        )

class PassengerNameSerializer(serializers.ModelSerializer):

    class Meta:
        model = Passenger
        fields = ("first_name", "last_name")


class PassengerIDSerializer(serializers.ModelSerializer):
    class Meta:
        model = Passenger
        fields = ("id", "id_document")
        extra_kwargs = {"id_document": {"required": True, "allow_null": False}}
