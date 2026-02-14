"""medistreams URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.first, name="first"),
    path('addpatient', views.addpatient, name="addpatient"),
    path('patient', views.patient, name="patient"),
    path('adddoctor', views.adddoctor, name="adddoctor"),
    path('consult/addconsultation', views.addconsultation, name="addconsultation"),
    path('doctor', views.doctor, name="doctor"),
    path('addlogin', views.addlogin, name="addlogin"),
    path('addstaff', views.addstaff, name="addstaff"),
    path('staffadding', views.staffadding, name="staffadding"),
    path('logout/', views.logout, name="logout"),
    path('viewpatient', views.viewpatient, name="viewpatient"),
    path('viewpatient1', views.viewpatient1, name="viewpatient1"),
    path('viewstaff', views.viewstaff, name="viewstaff"),
    path('viewconsultation', views.viewconsultation, name="viewconsultation"),
    path('viewdoctor', views.viewdoctor, name="viewdoctor"),
    path('update/<int:id>', views.update, name="update"),
    path('delete/<int:id>', views.delete, name="delete"),
    path('staffdelete/<int:id>', views.staffdelete, name="staffdelete"),
    path('staffupdate/<int:id>', views.staffupdate, name="staffupdate"),
    path('staffupdate/editstaff/<int:id>', views.editstaff, name="editstaff"),

    path('patientpassword/<int:id>', views.patientpassword, name="patientpassword"),

    path('doctorupdate/<int:id>', views.doctorupdate, name="doctorupdate"),
    path('doctordelete/<int:id>', views.doctordelete, name="doctordelete"),
    path('doctorupdate/editdoctor/<int:id>', views.editdoctor, name="editdoctor"),
    path('upadminpass/<int:id>', views.upadminpass, name="upadminpass"),
    path('changepassword2', views.changepassword2, name="changepassword2"),
    path('dash', views.dash, name="dash"),
    path('doctordash', views.doctordash, name="doctordash"),
    path('admindash', views.admindash, name="admindash"),
    path('changepassword', views.changepassword, name="changepassword"),
    path('viewpatientss', views.viewpatientss, name="viewpatientss"),
    path('doctorpassword/<int:id>', views.doctorpassword, name="doctorpassword"),
    path('viewprofile', views.viewprofile, name="viewprofile"),
    path('patientdash', views.patientdash, name="patientdash"),
    path('viewuserconsultaion', views.viewuserconsultaion, name="viewuserconsultaion"),
    path('userchangepassword', views.userchangepassword, name="userchangepassword"),

    path('staffpassword/<int:id>', views.staffpassword, name="staffpassword"),
    path('consult/<int:id>', views.consult, name="consult"),
    path('consultationupdate/<int:id>', views.consultationupdate, name="consultationupdate"),
    path('consultationupdate/editconsult/<int:id>', views.editconsult, name="editconsult"),
    path('consultationdelete/<int:id>', views.consultationdelete, name="consultationdelete"),

    path('admin/', admin.site.urls),
    path('update/patientupdate/<int:id>', views.patientupdate, name="patientupdate"),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



