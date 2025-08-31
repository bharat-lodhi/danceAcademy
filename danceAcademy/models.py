from django.db import models

class mstuser(models.Model):
    sno=models.AutoField(primary_key=True)
    name=models.CharField(max_length=40)
    mob=models.BigIntegerField()
    emailid=models.CharField(max_length=50,unique=True)
    pwd=models.CharField(max_length=20)
    dob=models.DateField()
    gender=models.CharField(max_length=10)
    city=models.CharField(max_length=30)
    role=models.CharField(max_length=20)