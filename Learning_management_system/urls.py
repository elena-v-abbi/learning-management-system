"""
URL configuration for Learning_management_system project.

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
from django.contrib import admin
from django.urls import path
from accounts.views import UserCreateView, FacultyProfileView
from rest_framework.authtoken.views import obtain_auth_token
from courses.views import CourseListCreateView,CourseDetailView,ModuleCreateView,LessonCreateView,LessonRetrieveUpdateDeleteView
from enrollment.views import EnrollmentListCreateView
from reviews.views import ReviewListCreateView, ReviewRetrieveUpdateDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', UserCreateView.as_view()),
    path('login/', obtain_auth_token),
    path('faculty/profile/', FacultyProfileView.as_view()),

    path('courses/', CourseListCreateView.as_view()),
    path('courses/<int:pk>/', CourseDetailView.as_view()),

    path('courses/<int:pk>/modules/', ModuleCreateView.as_view()),

    path('modules/<int:pk>/lessons/', LessonCreateView.as_view()),
    path('lessons/<int:pk>/', LessonRetrieveUpdateDeleteView.as_view()),

    path('enroll/',EnrollmentListCreateView.as_view()),

    path('reviews/', ReviewListCreateView.as_view()),
    path('reviews/<int:pk>/', ReviewRetrieveUpdateDeleteView.as_view()),
]