from django import forms
from django.forms import ModelForm
from .models import staff_reg

from .models import patient_reg

from .models import doctor_reg
class staffs(forms.ModelForm):
    class Meta():

        model=staff_reg
        fields="__all__"

class patients (forms.ModelForm):
    class Meta():

        model= patient_reg
        fields="__all__"

class doctors(forms.ModelForm):
    class Meta():

        model = doctor_reg
        fields = "__all__"


