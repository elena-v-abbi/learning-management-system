from django.db import models

from django.conf import settings
from courses.models import Course
class Enrollment(models.Model):

    student = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="enrollments")

    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name="enrollments")

    enrolled_at = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = (
        ("Active", "Active"),
        ("Completed", "Completed")
    )

    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default="Active")

    class Meta:
        unique_together = ("student", "course")

    def __str__(self):
        return self.student.username + " - " + self.course.course_name
