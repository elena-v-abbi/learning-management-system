from rest_framework import serializers

from .models import Review
from enrollment.models import Enrollment


class ReviewSerializers(serializers.ModelSerializer):

    class Meta:

        model = Review

        fields = "__all__"

        read_only_fields = ["id", "student", "created_at", "updated_at"]

    def validate(self, data):

        student = self.context["request"].user

        course = data.get("course")

        if not Enrollment.objects.filter(student=student,course=course).exists():

            raise serializers.ValidationError("You must enroll in this course before reviewing it.")

        existing_review = Review.objects.filter(student=student,course=course)

        if self.instance:

            existing_review=existing_review.exclude(pk=self.instance.pk)

        if existing_review.exists():

            raise serializers.ValidationError("you have already reviewed this")

        return data