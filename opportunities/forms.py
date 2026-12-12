from django import forms
from .models import Opportunity


class OpportunityForm(forms.ModelForm):

    class Meta:
        model = Opportunity

        fields = [
            'title',
            'organization',
            'category',
            'location',
            'description',
            'application_link',
            'deadline',
        ]

        widgets = {
            'deadline': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 5}
            ),
        }