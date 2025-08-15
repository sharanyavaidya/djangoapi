from .models import Student
from .serializers import StudentSerializer
from rest_framework import viewsets
# Create your views here.
#localhost:8000/myapp/students =>All CRUD operation
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class=StudentSerializer