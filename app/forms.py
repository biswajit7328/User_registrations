from django import forms
from app.models import *
from django.contrib.auth.models import User
from app.models import Profile



class UserMF(forms.ModelForm):
    class Meta:
        model=User
        #fields='__all__'
        fields=['username','password','email']
        widgets={'password':forms.PasswordInput}
        help_texts={'username':''}
        
class ProfileMF(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['address','profile_pic']
        #fields='__all__'




