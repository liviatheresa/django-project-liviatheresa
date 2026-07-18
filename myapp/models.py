from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    ROLE_CHOICES = [
        ('Tutor', 'Tutor'),
        ('Student', 'Student'),
        ('Parent', 'Parent'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=15)
    address = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class TutorAvailability(models.Model):

    tutor = models.ForeignKey(User, on_delete=models.CASCADE)
    available_date = models.DateField()
    available_time = models.TimeField()

    def __str__(self):
        return self.tutor.username


class Booking(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="student_booking"
    )

    tutor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="tutor_booking"
    )

    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.student.username} booked {self.tutor.username}"
    
class Assignment(models.Model):
    tutor = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    due_date = models.DateField()

    def __str__(self):
        return self.title 
     
class Achievement(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.IntegerField(default=0)

    def __str__(self):
        return self.student.username      