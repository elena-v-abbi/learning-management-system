
from rest_framework import serializers
from enrollment.models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):

    class Meta:
        
        model = Enrollment
        fields = "__all__"
        read_only_fields = ["id", "student", "enrolled_at", "status"]

    def validate_course(self, value):

        request = self.context.get("request")

        if Enrollment.objects.filter(student=request.user,course=value).exists():

            raise serializers.ValidationError("You are already enrolled in this course")

        return value