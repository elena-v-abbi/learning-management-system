from rest_framework.permissions import BasePermission,SAFE_METHODS


class IsFaculty(BasePermission):

    def has_permission(self, request, view):
        
        return request.user.is_authenticated and request.user.role == "Faculty"

    def has_object_permission(self, request, view, obj):

        if hasattr(obj, "user"):

            return request.user == obj.user
        
        if hasattr(obj, "faculty"):

            return request.user == obj.faculty.user
        
        if hasattr(obj, "course"):

            return request.user == obj.course.faculty.user
        
        if hasattr(obj, "module"):

            return request.user == obj.module.course.faculty.user
        
        return False

class IsEnrollmentOwner(BasePermission):

    def has_permission(self, request, view):

        return (request.user.is_authenticated and request.user.role == "Student")

    def has_object_permission(self, request, view, obj):

        return obj.student == request.user    


class  IsReviewOwnerOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):

        if request.method in SAFE_METHODS:

            return True

        return (request.user.role=="Student" and obj.student==request.user)
