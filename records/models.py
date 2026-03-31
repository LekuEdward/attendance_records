from django.db import models

# Create your models here.
class StudentAttendance(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=50)
    is_present = models.BooleanField(default=False)
    date = models.DateField(auto_now_add=True)