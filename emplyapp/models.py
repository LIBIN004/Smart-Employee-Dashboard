from django.db import models

class employees(models.Model):
    name=models.CharField(max_length=255)
    username=models.CharField(max_length=255)
    password=models.CharField(max_length=100)
    email=models.EmailField(default='example@example.com')
    dept=models.CharField(max_length=100)
    salary=models.DecimalField(max_digits=9, decimal_places=2)
    place=models.CharField(max_length=255)
    phone=models.CharField(max_length=255)
    dop=models.DateField()
    presentdays=models.IntegerField(default=0)
    totaldays = models.IntegerField(default=0)


class emplyperformance(models.Model):
    name=models.CharField(max_length=255)
    emply_id=models.IntegerField()
    decipline=models.IntegerField()
    time=models.IntegerField()
    task=models.IntegerField()
    presntation=models.IntegerField()
    pre=models.IntegerField(default=0)



class companypic(models.Model):
    photoname=models.CharField(max_length=255)
    image=models.ImageField(upload_to='photos/')
    uploaded_at=models.DateTimeField(auto_now_add=True)