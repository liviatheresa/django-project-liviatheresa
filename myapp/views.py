from django.shortcuts import render, redirect
from .models import Profile, TutorAvailability, Booking, Assignment, Achievement
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm, LoginForm, TutorAvailabilityForm, BookingForm, AssignmentForm
from django.contrib.auth.models import User
from django.contrib.auth import logout

def home(request):
    return render(request, 'home.html')

def tutor_dashboard(request):
    return render(request, 'tutor_dashboard.html')


def student_dashboard(request):
    return render(request, 'student_dashboard.html')


def parent_dashboard(request):
    return render(request, 'parent_dashboard.html')


def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            Profile.objects.create(
                user=user,
                role=form.cleaned_data['role'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address']
            )

            return redirect('home')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

def user_login(request):

    if request.method == 'POST':

        form = LoginForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()
            login(request, user)

            if user.is_superuser:
                return redirect('/admin/')

            profile = Profile.objects.get(user=user)

            if profile.role == "Tutor":
                return redirect('tutor_dashboard')

            elif profile.role == "Student":
                return redirect('student_dashboard')

            elif profile.role == "Parent":
                return redirect('parent_dashboard')

    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})

def tutor_list(request):
    tutors = Profile.objects.filter(role='Tutor')
    return render(request, 'tutor_list.html', {'tutors': tutors})

def add_availability(request):

    if request.method == 'POST':
        form = TutorAvailabilityForm(request.POST)

        if form.is_valid():
            availability = form.save(commit=False)
            availability.tutor = request.user
            availability.save()

            return redirect('home')

    else:
        form = TutorAvailabilityForm()

    return render(request, 'availability.html', {'form': form})

def book_tutor(request, tutor_id):

    tutor = User.objects.get(id=tutor_id)

    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.student = request.user
            booking.tutor = tutor
            booking.save()

            return redirect('tutor_list')

    else:
        form = BookingForm()

    return render(request, 'booking.html', {
        'form': form,
        'tutor': tutor
    })

def add_assignment(request):

    if request.method == "POST":
        form = AssignmentForm(request.POST)

        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.tutor = request.user
            assignment.save()

            return redirect('home')

    else:
        form = AssignmentForm()

    return render(request, "assignment.html", {"form": form})

def leaderboard(request):

    achievements = Achievement.objects.all().order_by('-score')

    return render(request, 'leaderboard.html', {
        'achievements': achievements
    })

def user_logout(request):
    logout(request)
    return redirect('login')



