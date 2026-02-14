import os
from django.shortcuts import render
from django.shortcuts import redirect

from medistreams import settings
from django.contrib import messages
from .models import adminlogin
from .models import staff_reg
from .forms import staffs
from .forms import patients
from .models import patient_reg
from .forms import doctors
from .models import *
from django.core.files.storage import FileSystemStorage
from .import blockchain


user_data = staff_reg.objects.all()                                   # Fetching all registered email id
user_container = []
for u in user_data:
    user_mail = u.email
    user_container.append(user_mail)
doctor_data = doctor_reg.objects.all()
doctor_container = []
for t in doctor_data:
    doctor_mail = t.email
    doctor_container.append(doctor_mail)

patient_data = patient_reg.objects.all()
patient_container = []
for t in patient_data:
    patient_mail = t.email_id
    patient_container.append(patient_mail)

admin_data = adminlogin.objects.all()
admin_container = []
for t in admin_data:
    admin_mail = t.email
    admin_container.append(admin_mail)

global registered_mails
registered_mails = user_container + doctor_container+patient_container+admin_container



def first(request):
    return render(request, 'index.html')

def addlogin(request):
    email = request.POST.get('email')
    password = request.POST.get('password')
    if adminlogin.objects.filter (email=request.POST['email'],password=password):
        request.session['admindetails'] = email
        request.session['admin'] = 'admin'
        return redirect(admindash)

    elif staff_reg.objects.filter (email=request.POST['email'],password=password, designation='Receptionist'):
        userdetail = staff_reg.objects.get(email=email, password=password)
        if userdetail.password == request.POST['password']:
            request.session['sid'] = userdetail.id
            request.session['sname'] = userdetail.name

            request.session['receptionist'] = email
            request.session['user'] = 'receptionist'
            return redirect(dash)

    elif doctor_reg.objects.filter(email=request.POST['email'], password=password):
        userdetail = doctor_reg.objects.get(email=email, password=password)
        if userdetail.password == request.POST['password']:
            request.session['did'] = userdetail.id
            request.session['dname'] = userdetail.name
            request.session['sp'] = userdetail.specialization

            request.session['email'] = email
            request.session['user'] = 'doctor'
            return redirect(doctordash)

    elif patient_reg.objects.filter(email_id=request.POST['email'], password=password):
        userdetail = patient_reg.objects.get(email_id=email, password=password)
        if userdetail.password == request.POST['password']:
            request.session['pid'] = userdetail.id
            request.session['pname'] = userdetail.name

            request.session['email'] = email
            request.session['user'] = 'patient'
            return redirect(patientdash)

    else:


     return render(request,'index.html', {'status': 'failed'})


def addstaff(request):
    if 'admin' in request.session:
        return render(request, 'admin/staff.html')
    else:
         return redirect(first)


def logout(request):
    session_keys = list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(first)

def staffadding(request):
    if 'admin' in request.session:
        if request.method == 'POST':
            # POST, generate bound form with data from the request
            form = staffs( request.POST,request.FILES)
            email=request.POST['email']

            # check if it's valid:
            if email in registered_mails:

                messages.add_message(request, messages.INFO, 'This mail id is already Registerd')
                return redirect(addstaff)
            else:
                if form.is_valid():
                    print("hello")
                #Insert into DB
                    form.save()
                    print("hi")

                #redirect to a new URL:
                    return render(request, 'admin/staff.html')
        else:
            # GET, generate unbound (blank) form
            form = staff_reg()
            return render(request,'admin/staff.html', {'form': form})

    else:
         return redirect(first)


def addpatient(request):
    if 'sname' in request.session:
        sel=doctor_reg.objects.values('specialization').distinct()
        return render(request, 'receptionist/patient.html',{'result':sel})
    else:
       return redirect('first')

def changepassword(request):
    if request.session.has_key('sid'):
        temp=request.session['sid']
        users =staff_reg.objects.get(id=temp)
    return render(request, 'receptionist/password.html',{'res':users})


def adddoctor(request):
    if 'admin' in request.session:
        return render(request, 'admin/doctor.html')
    else:
         return redirect(first)

def dash(request):
    if 'sname' in request.session:
        return render(request, 'receptionist/index.html')
    else:
         return redirect(first)

def patientdash(request):
    if 'pname' in request.session:
        return render(request,'patient/index.html')
    else:
         return redirect(first)


def admindash(request):
    if 'admin' in request.session:
     return render(request, 'admin/index.html')
    else:
         return redirect(first)

def doctordash(request):
    if 'dname' in request.session:
        return render(request, 'doctor/index.html')
    else:
         return redirect(first)


def patient(request):
    if 'sname' in request.session:
        if request.method == 'POST':
            name=request.POST['name']
            email=request.POST['email_id']
            address=request.POST['address']
            # POST, generate bound form with data from the request

    # creating the Block_chain class

            # block_chain = blockchain.Block_chain()
            # transaction1 = block_chain.newTransaction(name, email, address)

            # block_chain.newBlock(10123)


            # print("Genesis block: ", block_chain.chain)
            form = patients( request.POST)
            if email in registered_mails:

                messages.add_message(request, messages.INFO, 'This mail id is already Registerd')
                return redirect(addpatient)
            else:
                if form.is_valid():
                    form.save()

                    #redirect to a new URL:
                    return redirect(addpatient)
    else:
         return redirect(first)

def doctor(request):
    if 'admin' in request.session:
        if request.method == 'POST':
            # POST, generate bound form with data from the request
            form = doctors(request.POST,request.FILES)

            email=request.POST['email']
            if email in registered_mails:

                messages.add_message(request, messages.INFO, 'This mail id is already Registerd')
                return redirect(adddoctor)
            else:
                if form.is_valid():
                #Insert into DB
                    form.save()

                #redirect to a new URL:
                    return render(request, 'admin/doctor.html')
        else:
            # GET, generate unbound (blank) form
            form = doctor_reg()
            return render(request,'admin/doctor.html', {'form': form})
    else:
         return redirect(first)

def viewpatient(request):
    if 'sname' in request.session:
        user=patient_reg.objects.all()
        return render(request,'receptionist/viewpatient.html',{'result':user})
    else:
         return redirect(first)

def viewpatientss(request):
    if 'dname' in request.session:
        user=patient_reg.objects.filter(speciaization=request.session['sp'],status='pending')
        return render(request,'doctor/viewpatient.html',{'result':user})

    else:
         return redirect(first)



def update(request,id):
    if 'sname' in request.session:
        user=patient_reg.objects.get(pk=id)

        return render(request,'receptionist/patientupdate.html',{'result':user})
    else:
         return redirect(first)

def consult(request,id):
    if 'dname' in request.session:
        user=patient_reg.objects.get(pk=id)
        if request.session.has_key('did'):
            temp=request.session['did']
            users =doctor_reg.objects.get(id=temp)
            return render(request,'doctor/consultation.html',{'result':user,'res':users})
    else:
         return redirect(first)



def patientupdate(request,id):
    if 'sname' in request.session:
        context = {}
        if request.method == 'POST':
            p=patient_reg.objects.get(id=id)
            p.name=request.POST['name']
            p.age=request.POST['age']
            p.mobile_no=request.POST['mobile_no']
            p.symptoms=request.POST['symptoms']
            p.email_id=request.POST['email_id']
            p.password=request.POST['password']
            p.Confirm_password=request.POST['Confirm_password']

            p.save()

        return redirect(viewpatient)
    else:
         return redirect(first)







def delete(request,id):
    user=patient_reg.objects.get(id=id)
    user.delete()
    return redirect(viewpatient)

def viewpatient1(request):
    if 'admin' in request.session:
        user=patient_reg.objects.all()
        return render(request,'admin/viewpatient1.html',{'result':user})
    else:
         return redirect(first)


def viewstaff(request):
    if 'admin' in request.session:
        user=staff_reg.objects.all()
        return render(request,'admin/viewstaff.html',{'result':user})
    else:
         return redirect(first)



def consultationdelete(request,id):
    user=doctorconsultation.objects.get(id=id)
    user.delete()
    return redirect(viewconsultation)

def staffdelete(request,id):
    user=staff_reg.objects.get(id=id)
    user.delete()
    return redirect(viewstaff)

def viewdoctor(request):
    if 'admin' in request.session:
        user = doctor_reg.objects.all()
        return render(request,'admin/viewdoctor.html',{'result':user})
    else:
         return redirect(first)

def viewconsultation(request):
    if request.session.has_key('did'):
        temp = request.session['did']
        users = doctor_reg.objects.get(id=temp)
        user = doctorconsultation.objects.filter(doctor_id=temp)
        return render(request,'doctor/viewconsultation.html',{'result':user})
    else:
         return redirect(first)


def doctorupdate(request,id):
    if 'admin' in request.session:
        user = doctor_reg.objects.get(pk=id)
        return render(request,'admin/doctorupdate.html',{'result':user})
    else:
         return redirect(first)

def editdoctor(request,id):
    if 'admin' in request.session:
    # user = doctor_reg.objects.get(id=id)
    # form = doctors(request.POST,instance = user)
    # if form.is_valid():
    #     form.save()
            tbl=doctor_reg.objects.get(id=id)
            if len(request.FILES) != 0:
                image=request.FILES['image']
                split_tup = os.path.splitext(image.name)
                file_extension = split_tup[1]
                # folder path
                dir_path = settings.MEDIA_ROOT
                count = 0
                # Iterate directory
                for path in os.listdir(dir_path):
                # check if current path is a file
                    if os.path.isfile(os.path.join(dir_path, path)):
                        count += 1
                filecount=count+1
                filename=str(filecount)+"."+file_extension
                obj=FileSystemStorage()
                file=obj.save(filename,image)

            tbl.image=image
            tbl.name=request.POST.get("name")
            tbl.address=request.POST.get("address")
            tbl.email=request.POST.get("email")
            tbl.password=request.POST.get("password")
            tbl.Confirm_password=request.POST.get("Confirm_password")
            tbl.mobile_no=request.POST.get("mobile_no")
            tbl.qualification=request.POST.get("qualification")
            tbl.department=request.POST.get("department")
            tbl.specialization=request.POST.get("specialization")
            tbl.save()
            messages.add_message(request, messages.INFO, 'Updated successfully.')
            return redirect('/viewdoctor')
    else:
         return redirect(first)



def doctordelete(request,id):
    user=doctor_reg.objects.get(id=id)
    user.delete()
    return redirect(viewdoctor)

def staffupdate(request,id):
    if 'admin' in request.session:
        user=staff_reg.objects.get(pk=id)

        return render(request,'admin/staffupdate.html',{'result':user})
    else:
         return redirect(first)
def editstaff(request,id):

    # user=staff_reg.objects.get(id=id)
    # form = staffs(request.POST,instance = user)
    # if form.is_valid():
    #     form.save()

    # return redirect(viewstaff)
 if 'admin' in request.session:
        tbl=staff_reg.objects.get(id=id)
        if len(request.FILES) != 0:
                image=request.FILES['image']
                split_tup = os.path.splitext(image.name)
                file_extension = split_tup[1]
                # folder path
                dir_path = settings.MEDIA_ROOT
                count = 0
                # Iterate directory
                for path in os.listdir(dir_path):
                # check if current path is a file
                    if os.path.isfile(os.path.join(dir_path, path)):
                        count += 1
                filecount=count+1
                filename=str(filecount)+"."+file_extension
                obj=FileSystemStorage()
                file=obj.save(filename,image)
                tbl.image=image
        tbl.name=request.POST.get("name")
        tbl.address=request.POST.get("address")
        tbl.email=request.POST.get("email")
        tbl.password=request.POST.get("password")
        tbl.Confirm_password=request.POST.get("Confirm_password")
        tbl.mobile_no=request.POST.get("mobile_no")
        tbl.designation=request.POST.get("designation")
        tbl.department=request.POST.get("department")

        tbl.save()
        messages.add_message(request, messages.INFO, 'Updated successfully.')
        return redirect('/viewstaff')
 else:
         return redirect(first)

def changepassword2(request):
    if request.session.has_key('did'):
        temp=request.session['did']
        users =doctor_reg.objects.get(id=temp)
    return render(request, 'doctor/password.html',{'res':users})


def userchangepassword(request):
    if request.session.has_key('pid'):
        temp=request.session['pid']
        users =patient_reg.objects.get(id=temp)
    return render(request, 'patient/password.html',{'res':users})


 

def doctorpassword(request,id):
    user = doctor_reg.objects.get(id=id)
    # a=user.name
    # b=user.address
    # c=user.email
    # d=user.mobile_no
    # i=user.qualification
    # j=user.department

    if request.method == "POST":
        user.password=request.POST.get('password')
        user.Confirm_password=request.POST.get('Confirm_password')

      
        user.save()

        return redirect(changepassword2)

def patientpassword(request,id):
    user = patient_reg.objects.get(id=id)
    a=user.name
    b=user.address
    c=user.email_id
    d=user.mobile_no
    i=user.symptoms
    j=user.age

    if request.method == "POST":
        h=request.POST.get('password')
        g=request.POST.get('Confirm_password')

        mov=patient_reg(name=a,address=b,email_id=c,mobile_no=d,symptoms=i,age=j,password=h,Confirm_password=g,id=id)
        mov.save()

        return render(request, 'patient/password.html')




def upadminpass(request,id):
    user = adminlogin.objects.get(id=id)
    a=user.email
    if request.method == "POST":
        b=request.POST.get('password')
        mov=adminlogin(email=a,password=b,id=id)
        mov.save()

        return render(request, 'admin/cpassword.html')

def staffpassword(request,id):
    user = staff_reg.objects.get(id=id)
    a=user.name
    b=user.address
    c=user.email
    d=user.mobile_no
    f=user.image
    i=user.department
    j=user.designation

    if request.method == "POST":
        h=request.POST.get('password')
        g=request.POST.get('Confirm_password')

        mov=staff_reg(name=a,address=b,email=c,mobile_no=d,image=f,department=i,designation=j,password=h,Confirm_password=g,id=id)
        mov.save()

        return render(request, 'receptionist/password.html')

def addconsultation(request):
    if 'dname' in request.session:
        if request.method == "POST":
            name=request.POST.get('name')
            age=request.POST.get('age')
            date = request.POST.get('date')
            symptoms = request.POST.get('symptoms')
            medicine= request.POST.get('medicine')
            remark = request.POST.get('remark')
            doctor_id = request.POST.get('doctor_id')
            doctor_name = request.POST.get('doctor_name')

            mov = doctorconsultation(patient_id=name,age=age,date=date,doctor_id=doctor_id,doctor_name=doctor_name,symptoms=symptoms,medicine=medicine,remark=remark)
            mov.save()
            sel=patient_reg.objects.get(name=name)
            a=sel.name
            b=sel.address
            c=sel.symptoms
            d=sel.age
            e=sel.mobile_no
            f=sel.email_id
            g=sel.password
            h=sel.Confirm_password
            i=sel.speciaization
            idd=sel.id
            ins = patient_reg(name=a,address=b,symptoms=c,age=d,mobile_no=e,email_id=f,password=g,Confirm_password=h,speciaization=i,status='consult',id=idd)
            ins.save()
            return redirect(viewpatientss)
    else:
         return redirect(first)


def consultationupdate(request,id):
    user = doctorconsultation.objects.get(pk=id)
    if request.session.has_key('did'):
        temp = request.session['did']
        users = doctor_reg.objects.get(id=temp)
        return render(request,'doctor/consultationupdate.html',{'result':user,'res':users})

    else:
         return redirect(first)

def editconsult(request,id):
    if 'dname' in request.session:
        if request.method == "POST":
            name=request.POST.get('name')
            age=request.POST.get('age')
            date = request.POST.get('date')
            symptoms = request.POST.get('symptoms')
            medicine= request.POST.get('medicine')
            remark = request.POST.get('remark')
            doctor_id = request.POST.get('doctor_id')
            doctor_name = request.POST.get('doctor_name')

            mov = doctorconsultation(patient_id=name,age=age,date=date,doctor_id=doctor_id,doctor_name=doctor_name,symptoms=symptoms,medicine=medicine,remark=remark,id=id)
            mov.save()

            return redirect(viewconsultation)
    else:
         return redirect(first)

def viewprofile(request):
    if request.session.has_key('pid'):
        temp=request.session['pid']
        users =patient_reg.objects.get(id=temp)
        return render(request, 'patient/patient.html',{'res':users})
    else:
         return redirect(first)




def viewuserconsultaion(request):
    if request.session.has_key('pname'):
        temp=request.session['pname']
        print(temp)
        users =patient_reg.objects.get(name=temp)
        user=doctorconsultation.objects.filter(patient_id=temp)
        return render(request,'patient/viewconsultaion.html',{'result':user})
    else:
         return redirect(first)
