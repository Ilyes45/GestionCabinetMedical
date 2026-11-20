from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,MaxLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

# Create your models here.



class Speciality (models.Model):
    name=models.CharField(max_length=50)

class User (AbstractUser):
    pass   

number_validator=RegexValidator(
        regex=r'^\d{8}$',message="compose exactement de 8 chiffre")

def birth_date_validator(date):
    if date>= timezone.localdate():
        raise ValidationError("la date de naissance doit etre anterieur la date de")

class Doctor (User):
    license_number= models.CharField(max_length=6,unique=True,validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone=models.CharField(max_length=8,unique=True,validators=[number_validator])
    specialities=models.ManyToManyField(Speciality,related_name="Doctors")

class Patient (User):
    national_id=models.CharField(max_length=8,unique=True)
    phone=models.CharField(max_length=8,unique=True,validators=[number_validator])
    birth_date=models.DateField(blank=True,validators={birth_date_validator})

