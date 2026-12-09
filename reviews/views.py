from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import authentication

from accounts.permissions import IsReviewOwnerOrReadOnly
from .serializers import ReviewSerializers
from .models import Review


class ReviewListCreateView(ListCreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsReviewOwnerOrReadOnly]

    serializer_class = ReviewSerializers

    def get_queryset(self):

        queryset = Review.objects.all()

        course_id = self.request.query_params.get("course")

        if course_id:

            queryset = queryset.filter(course_id=course_id)

        return queryset

    def perform_create(self, serializer):

        serializer.save(student=self.request.user)

class ReviewRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsReviewOwnerOrReadOnly]

    serializer_class=ReviewSerializers

    def get_queryset(self):
        return Review.objects.all()