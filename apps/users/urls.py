from django.urls import path
from .views import SignupView, LoginView, UserViewSet

urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('users/', UserViewSet.as_view({'get': 'list'}), name='user'),
    ]