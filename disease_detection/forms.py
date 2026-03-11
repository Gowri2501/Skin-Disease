from django import forms
from .models import SkinDiseaseModel

class SkinDiseaseForm(forms.ModelForm):
    class Meta:
        model=SkinDiseaseModel
        exclude = ['p_disease']
        # fields = ['p_id', 'p_name', 'p_email', 'p_image','p_disease']
        labels={
            'p_id':"Patient ID",
            'p_name':"Patient Name",
            'p_email': "Patient Email",
            # 'p_disease':"Patient Disease"
        }
