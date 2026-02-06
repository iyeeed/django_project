from django import forms
from .models import Match, Team, Stadium

class MatchForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = [
            'home_team', 'away_team', 'stadium', 'date_time', 
            'home_score', 'away_score', 'status', 'referee', 
            'attendance', 'notes'
        ]
        widgets = {
            'date_time': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        home_team = cleaned_data.get('home_team')
        away_team = cleaned_data.get('away_team')
        
        if home_team and away_team and home_team == away_team:
            raise forms.ValidationError(
                "Home team and away team must be different."
            )
        
        return cleaned_data

class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'logo', 'founded_year', 'city', 'manager']
        widgets = {
            'founded_year': forms.NumberInput(attrs={
                'min': 1800,
                'max': 2100
            })
        }

class StadiumForm(forms.ModelForm):
    class Meta:
        model = Stadium
        fields = ['name', 'location', 'capacity', 'image', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'capacity': forms.NumberInput(attrs={'min': 100})
        }