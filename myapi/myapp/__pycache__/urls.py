from django.urls import path,include
from .views import StudentViewSet
from . import views
from rest_framework.routers import DefaultRouter
router=DefaultRouter()
router.register(f"student",StudentViewSet)
urlpatterns=[path('',include(router.urls))]
#localhost:8000/myapp/student/