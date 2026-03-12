from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Recipe, CustomUser

class CustomUserForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("username", "password1", "password2")

        
class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'description', 'image']


class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['title', 'description', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'size': '60'}), 
            
            'description': forms.Textarea(attrs={'rows': '15', 'cols': '62'}),
        }