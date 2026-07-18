from django.contrib import admin
from .models import Profile
from .models import TutorAvailability,Booking
from .models import Assignment
from .models import Achievement

admin.site.register(Profile)
admin.site.register(TutorAvailability)
admin.site.register(Booking)
admin.site.register(Assignment)
admin.site.register(Achievement)