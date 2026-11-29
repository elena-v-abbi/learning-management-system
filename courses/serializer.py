from rest_framework import serializers
from .models import Course, Module, Lesson


class CourseSerializer(serializers.ModelSerializer):

    modules = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Course
        fields = "__all__"
        read_only_fields = ["faculty"]

    def get_modules(self, obj):
        module_objects = Module.objects.filter(course=obj)
        serializer_instance = ModuleSerializer(module_objects, many=True)
        return serializer_instance.data


class ModuleSerializer(serializers.ModelSerializer):

    lessons = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Module
        fields = ["id", "title", "description", "course", "lessons"]
        read_only_fields = ["id", "course"]

    def get_lessons(self, obj):
        lesson_objects = Lesson.objects.filter(module=obj)
        serializer_instance = LessonSerializer(lesson_objects, many=True)
        return serializer_instance.data


class LessonSerializer(serializers.ModelSerializer):

    class Meta:
        model = Lesson
        fields = ["id", "title", "content", "video_url", "module"]
        read_only_fields = ["id", "module"]