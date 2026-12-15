from django import forms
from .models import Opportunity, UserProfile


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


class UserProfileForm(forms.ModelForm):

    class Meta:
        model = UserProfile

        fields = [
            'full_name',
            'university',
            'course',
            'skills',
            'career_interests',
        ]

        widgets = {
            'skills': forms.Textarea(attrs={'rows': 3}),
            'career_interests': forms.Textarea(attrs={'rows': 3}),
        }