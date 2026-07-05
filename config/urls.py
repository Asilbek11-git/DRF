from django.urls import path
from main.views import UserListAPIView,UserDetailAPIView,ObHavoAPIView
from django.contrib import admin
from django.urls import path




urlpatterns = [
 
    path('admin/', admin.site.urls),
    path('api/users/', UserListAPIView.as_view()),
    path('api/users/<int:id>/', UserDetailAPIView.as_view()),
    path("api/ob-havo/",ObHavoAPIView.as_view()),
]
