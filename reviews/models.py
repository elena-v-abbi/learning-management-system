from django.db import models
from courses.models import Course
from django.conf import settings
# Create your models here.

class Review(models.Model):

    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="reviewss")

    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name="reviewss")

    rating=models.FloatField()

    feedback=models.TextField(null=True)

    created_at=models.DateTimeField(auto_now_add=True)

    updatated_at=models.DateTimeField(auto_now=True)

    class Meta:

        constraints=[models.UniqueConstraint(fields=["student","course"],name="unique_st_co_review")]

        def __str__(self):

            return f"{self.student}-{self.course}-{self.rating}"