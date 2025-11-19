from .views import FeedbackView
from django.urls import path

urlpatterns = [
    path('feedbacks/', FeedbackView.as_view(), name='feedback'),
    path('feedbacks/<int:pk>/', FeedbackView.as_view(), name='feedback-detail'),
]