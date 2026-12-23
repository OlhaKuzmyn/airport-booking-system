"""
URL configuration for airport_booking_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/bookings/", include("apps.city.urls")),
    path("api/bookings/", include("apps.country.urls")),
    path("api/bookings/", include("apps.airport.urls")),
    path("api/bookings/", include("apps.aircraft_type.urls")),
    path("api/bookings/", include("apps.aircraft.urls")),
    path("api/bookings/", include("apps.airline.urls")),
    path("api/bookings/", include("apps.flight.urls")),
    path("api/bookings/", include("apps.user.urls")),
    path("api/bookings/", include("apps.passenger.urls")),
    path("api/bookings/", include("apps.booking.urls")),
    path("api/bookings/", include("apps.ticket.urls")),
] + [
    path('silk/', include("silk.urls", namespace="silk"))
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
