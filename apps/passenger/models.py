import os
import uuid

from django.db import models
from django.utils.text import slugify

from apps.user.models import User


def pax_doc_file_path(instance, filename):
    _, extension = os.path.splitext(filename)
    filename = f"{slugify(instance.last_name)}-{uuid.uuid4()}{extension}"
    return os.path.join("uploads/passengers/", filename)


class Passenger(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField(blank=True, null=True)
    user = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True
    )
    id_document = models.ImageField(
        blank=True,
        null=True,
        upload_to=pax_doc_file_path,
    )
