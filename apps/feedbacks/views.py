from django.shortcuts import render
from django.template.context_processors import request
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Feedback
from .serializers import FeedbackSerializer

# Create your views here.

class FeedbackView(generics.CreateAPIView, generics.UpdateAPIView):
    queryset = Feedback.objects.all()
    permission_classes = [IsAuthenticated]
    serializer_class = FeedbackSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_queryset(self):
        return Feedback.objects.filter(user=self.request.user)







        



