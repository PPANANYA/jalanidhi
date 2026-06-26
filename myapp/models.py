from django.db import models
from django.contrib.auth.models import User


# Create your models here.


class Consumer(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Gender = models.CharField(max_length=100)
    Phone = models.CharField(max_length=15)
    HouseName = models.CharField(max_length=100)
    Place = models.CharField(max_length=100)
    Post = models.CharField(max_length=100)
    District = models.CharField(max_length=100)
    Pin = models.CharField(max_length=10)
    Photo = models.CharField(max_length=400)
    Status = models.CharField(max_length=20, default='pending')
    AUTHUSER = models.OneToOneField(User, on_delete=models.CASCADE)


class Area(models.Model):
    AreaName = models.CharField(max_length=100, unique=True)


class SubAdmin(models.Model):
    Name = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Phone = models.CharField(max_length=15)
    Place = models.CharField(max_length=100)
    Post = models.CharField(max_length=100)
    District = models.CharField(max_length=100)
    Pin = models.CharField(max_length=10)
    Photo = models.CharField(max_length=400)
    AREA = models.ForeignKey(Area, on_delete=models.CASCADE)
    AUTHUSER = models.OneToOneField(User, on_delete=models.CASCADE)


class ConnectionRequest(models.Model):
    CONSUMER = models.ForeignKey(Consumer, on_delete=models.CASCADE)
    AREA = models.ForeignKey(Area, on_delete=models.CASCADE)
    Status = models.CharField(max_length=50, default='pending')
    ConnectionType = models.CharField(max_length=50)
    IDProof = models.CharField(max_length=400)
    AddressProof = models.CharField(max_length=400)
    AppliedDate = models.DateField()


class Billing(models.Model):
    CONNECTIONREQUEST = models.ForeignKey(ConnectionRequest, on_delete=models.CASCADE)
    Amount = models.FloatField()
    BillDate = models.DateField()
    DueDate = models.DateField()
    CurrentReading=models.CharField(max_length=100)
    Status = models.CharField(max_length=20, default='pending')


class Payment(models.Model):
    BILL = models.ForeignKey(Billing, on_delete=models.CASCADE)
    AmountPaid = models.FloatField()
    PaymentDate = models.DateField()

class Complaint(models.Model):
    Complaint= models.CharField(max_length=100)
    Reply= models.CharField(max_length=100)
    Status= models.CharField(max_length=100)
    Date = models.DateField()
    CONSUMER = models.ForeignKey(Consumer, on_delete=models.CASCADE)



class Feedback(models.Model):
    Feedback= models.CharField(max_length=100)
    Date = models.DateField()
    CONSUMER = models.ForeignKey(Consumer, on_delete=models.CASCADE)

class Notification(models.Model):
    message = models.CharField(max_length=300)
    Date = models.DateField()
    SUBADMIN = models.ForeignKey(SubAdmin, on_delete=models.CASCADE)


