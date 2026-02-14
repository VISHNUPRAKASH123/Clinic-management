from django.db import models

class adminlogin(models.Model):
    email = models.CharField(max_length=150)
    password = models.CharField(max_length=150)

class receptionistlogin(models.Model):
    email = models.CharField(max_length=150)
    password = models.CharField(max_length=150)



class doctor_reg(models.Model):
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=150)
    email = models.CharField(max_length=150)
    password = models.CharField(max_length=150)
    Confirm_password = models.CharField(max_length=150)
    mobile_no = models.CharField(max_length=150)
    image = models.FileField(max_length=150)
    qualification = models.CharField(max_length=150)
    department = models.CharField(max_length=150)
    specialization = models.CharField(max_length=150)
    '''public_key = models.CharField(max_length=150)
       private_key = models.CharField(max_length=150)'''


class staff_reg(models.Model):
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=150)
    email = models.CharField(max_length=150)
    password = models.CharField(max_length=150)
    Confirm_password = models.CharField(max_length=150)
    mobile_no = models.CharField(max_length=150)
    image = models.FileField(max_length=150)
    department = models.CharField(max_length=150)
    designation = models.CharField(max_length=150)

class patient_reg(models.Model):
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=150)
    symptoms = models. CharField(max_length=150)
    age = models.CharField(max_length=150)
    mobile_no = models.CharField(max_length=150)
    email_id = models.CharField(max_length=150)
    password = models.CharField(max_length=150)
    Confirm_password = models.CharField(max_length=150)
    speciaization = models.CharField(max_length=150)
    status = models.CharField(max_length=150)
    '''public_key = models.CharField(max_length=150)
    private_key = models.CharField(max_length=150)'''

class doctorconsultation(models.Model):
    doctor_id = models.CharField(max_length=150)
    doctor_name = models.CharField(max_length=150)
    patient_id = models.CharField(max_length=150)
    symptoms = models.CharField(max_length=150)
    date = models.CharField(max_length=150)
    remark= models.CharField(max_length=150)
    age = models. CharField(max_length=150)
    medicine = models.CharField(max_length=150)


class blockchainoutput(models.Model):
    output = models.CharField(max_length=150)
   

