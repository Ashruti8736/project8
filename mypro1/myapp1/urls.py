from django.urls import include
from rest_framework import routers
from .views import BlogViewSet
from django.urls import path

router= routers.DefaultRouter()
router.register(r'blogs', BlogViewSet)

urlpatterns = [
    path('user/',include(router.urls))
    
]