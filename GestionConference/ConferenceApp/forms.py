from django import forms
from .models import Conference  
class ConferenceModel(forms.ModelForm):
    class Meta:
        model=Conference
        fields=['name','start_date','end_date','location','description', 'theme']
        labels={
            'name':'Conference Name',
            'start_date':'Start Date',
            'end_date':'End Date',
            'location':'Location',
            'description':'Description',
            'theme':'Theme',}
        widgets={
            'name':forms.TextInput(
                attrs={
                    'placeholder':'Conference Name'
                }
            ),
            'start_date':forms.DateInput(
                attrs={
                    'type':'date',
                    'placeholder':'Start Date'
                }
            ),
            'end_date':forms.DateInput(
                attrs={
                    'type':'date',
                    'placeholder':'End Date'
                }
            ),
            }