from django import forms
from .models import ContactMessage, Education, Skill, Project, Experience, Profile

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ita nia naran'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Assuntu'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Mensajen'}),
        }


class BootstrapModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class EducationForm(BootstrapModelForm):
    class Meta:
        model = Education
        fields = '__all__'


class SkillForm(BootstrapModelForm):
    class Meta:
        model = Skill
        fields = '__all__'


class ProjectForm(BootstrapModelForm):
    class Meta:
        model = Project
        fields = '__all__'


class ExperienceForm(BootstrapModelForm):
    class Meta:
        model = Experience
        fields = '__all__'
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'end_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }

class ProfileForm(BootstrapModelForm):
    class Meta:
        model = Profile
        fields = '__all__'
        widgets = {
            'short_intro': forms.Textarea(attrs={'rows': 3}),
            'biography': forms.Textarea(attrs={'rows': 6}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'birth_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }