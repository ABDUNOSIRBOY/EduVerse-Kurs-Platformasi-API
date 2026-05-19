from rest_framework.serializers import ModelSerializer
from . models import Course, Lesson, Enrollment, Review

class CourseSerializer(ModelSerializer):

    class Meta:
        model = Course
        fields = '__all__'
        
class LessonSerializer(ModelSerializer):

    class Meta:
        model = Lesson
        fields = '__all__'

class EnrollmentSerializer(ModelSerializer):

    class Meta:
        model = Enrollment
        fields = '__all__'

class ReviewSerializer(ModelSerializer):

    class Meta:
        model = Review
        fields = '__all__'

