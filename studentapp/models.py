from django.db import models

# Create your models here.

class admission(models.Model):
    batchid=models.IntegerField()
    admissionno=models.AutoField(primary_key=True)
    admissiondate=models.DateField()
    emailid=models.EmailField( max_length=25)
    batchtitle=models.CharField(max_length=20)  
    teachername=models.CharField(max_length=20)   
    batchtime=models.CharField(max_length=20)