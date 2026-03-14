from django import forms

class HypertensionForm(forms.Form):

    age = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    gender = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    bmi = forms.FloatField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    systolic_bp = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    diastolic_bp = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    cholesterol = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    smoking = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    physical_activity = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))
