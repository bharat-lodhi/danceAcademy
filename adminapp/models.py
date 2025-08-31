from django.db import models

# Create your models here.

class addcourse(models.Model):
    courseid=models.AutoField(primary_key=True)
    category=models.CharField(max_length=20)
    coursename=models.CharField(max_length=20)
    fees=models.IntegerField()
    duration=models.CharField(max_length=50)
    coursedetails=models.CharField(max_length=100)
    
    
class addbatch (models.Model):
    courseid=models.ForeignKey("addcourse",on_delete=models.CASCADE)
    batchid=models.AutoField(primary_key=True)
    batchtitle=models.CharField(max_length=20)
    startdate=models.CharField(max_length=20)
    teachername=models.CharField(max_length=25)
    batchstatus=models.IntegerField(default=1)
    batchtime=models.CharField(max_length=20)
    
    
class fileupload(models.Model):
    sno=models.AutoField(primary_key=True)
    name=models.CharField(max_length=30)
    file=models.CharField(max_length=30)
    