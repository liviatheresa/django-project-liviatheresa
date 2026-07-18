from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/',views.user_login,name='login'),
    path('tutors/', views.tutor_list, name='tutor_list'),
    path('availability/', views.add_availability, name='availability'),
    path('book/<int:tutor_id>/', views.book_tutor, name='book_tutor'),
    path('assignment/', views.add_assignment, name='assignment'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('logout/', views.user_logout, name='logout'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
path('tutor-dashboard/', views.tutor_dashboard, name='tutor_dashboard'),
path('parent-dashboard/', views.parent_dashboard, name='parent_dashboard'),
]   