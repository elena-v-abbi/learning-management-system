from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import authentication
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsFaculty
from .models import Course,Module,Lesson
from .serializer import CourseSerializer,ModuleSerializer,LessonSerializer
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from rest_framework.response import Response




class CourseListCreateView(ListCreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsFaculty]

    serializer_class = CourseSerializer

    def get_queryset(self):

        return Course.objects.filter(faculty__user=self.request.user)

    def perform_create(self, serializer):

        serializer.save(faculty=self.request.user.faculty_member)


class CourseDetailView(RetrieveUpdateDestroyAPIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsFaculty]

    serializer_class=CourseSerializer

    def get_queryset(self):

        return Course.objects.filter(faculty__user=self.request.user)


class ModuleCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [IsFaculty]
    
    def post(self,request,pk = None):
    
        form_data = request.data
    
        course_object = get_object_or_404(Course,id = pk)

        serializer_instance=ModuleSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(course=course_object)

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

class ModuleRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsFaculty]

    serializer_class = ModuleSerializer

    def get_queryset(self):

        return Module.objects.filter(course__faculty__user = self.request.user)


class LessonCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsFaculty]

    def post(self, request, pk=None):

        form_data = request.data

        module_object = get_object_or_404(Module, id=pk)

        self.check_object_permissions(request, module_object)

        serializer_instance = LessonSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(module=module_object)

            return Response(serializer_instance.data, status=201)
        
        else:
            
            return Response(serializer_instance.errors, status=400)


class LessonRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsFaculty]

    serializer_class = LessonSerializer

    def get_queryset(self):
        
        return Lesson.objects.filter(module__course__faculty__user=self.request.user)