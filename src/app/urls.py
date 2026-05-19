from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourseViewSet, LessonViewSet, EnrollmentViewSet, ReviewViewSet

r = DefaultRouter()
r.register("course", CourseViewSet)
r.register("lesson", LessonViewSet)
r.register("enrollment", EnrollmentViewSet)
r.register("review", ReviewViewSet)


urlpatterns = [
    path('', include(r.urls))
]