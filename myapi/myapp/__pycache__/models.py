from django.db import models
#create your models here.
class student(models.Model):
  stuid=models.IntegerField()
  rollno=models.CharField(max_length=5)
  name=models.CharField(max_length=50)
  dept=models.CharField(max_length=10)
  address=models.TextField()
  def__str__(self):
     return self.stuid