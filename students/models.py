
# Create your models here.
import os
import uuid
from django.db import models

def unique_photo_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{uuid.uuid4().hex}.{ext}"
    return os.path.join('student_photos', filename)

class Student(models.Model):
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=10)
    section = models.CharField(max_length=10)
    id_number = models.CharField(max_length=20, unique=True)
    photo = models.ImageField(upload_to=unique_photo_path)

    def __str__(self):
        return f"{self.name} - {self.id_number}"
