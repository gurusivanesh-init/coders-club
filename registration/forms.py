from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Registration
from crispy_forms.helper import FormHelper
from crispy_forms.bootstrap import Field, InlineRadios, TabHolder, Tab
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit, Layout, Div, Fieldset
from django.contrib.auth.models import User      
from django.core.exceptions import ValidationError
class eventRegistrationUpdateForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['Reg_No','Event_Name','Suggestions','Feedback']
        
        
class contestRegistrationUpdateForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['Reg_No','Event_Name','problem_solved','Suggestions','Feedback']
    
class SignUpForm(UserCreationForm):
    dept_choices = (
        ('Computer Science and Engineering ', 'Computer Science and Engineering '),
        ('Computer Science and Business Systems ', 'Computer Science and Business Systems '),
        ('Information Technology', 'Information Technology'),
        ('Electronics and Communication Engineering', 'Electronics and Communication Engineering'),
        ('Data Science', 'Data Science'),
        ('Master of Computer Applications', 'Computer Applications'),
        ('Electrical and Electronics Engineering', 'Electrical and Electronics Engineering'),
        ('Mechanical Engineering', 'Mechanical Engineering'),
        ('Mechatronics', 'Mechatronics'),
        ('Civil Engineering', 'Civil Engineering'),
    )
    batch_choices=(
        ('2019-2023','2019-2023'),
        ('2020-2024','2020-2024'),
        ('2021-2025','2020-2025'),
        ('2022-2026','2022-2026'),
        ('2023-2027','2023-2027'),
        ('2024-2028','2024-2028'),
        ('2025-2029','2025-2029'),
    )
    email=forms.EmailField(max_length=250)
    first_name=forms.CharField(max_length=150)
    last_name=forms.CharField(max_length=150)
    department = forms.CharField(max_length=50,widget=forms.Select(choices= dept_choices))
    batch = forms.CharField(max_length=50,widget=forms.Select(choices= batch_choices))
    class Meta:
        model=User
        fields=('username','email','first_name','last_name','password1','password2')
        help_texts={
            'username':'Name_RegNumber (Ex: Subash_19C105)',
            'email':'Use college mail id',
        }
    def clean_email(self):
        email=self.cleaned_data['email'].lower()
        username=self.cleaned_data['username'].upper()
        if User.objects.filter(email=email):
            raise ValidationError("This email address already exixts.")
        if User.objects.filter(username=username):
            raise ValidationError("This email address already exixts.")
        return email
    def clean_username(self):
        return self.cleaned_data['username'].upper()