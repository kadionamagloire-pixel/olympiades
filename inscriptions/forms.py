from django import forms
from django.core.exceptions import ValidationError
from .models import Candidat, Ecole

class InscriptionForm(forms.ModelForm):
    code_ecole = forms.CharField(
        max_length=20,
        label="Code d'accès de l'école",
        widget=forms.TextInput(attrs={'placeholder': 'Entrez le code de votre école'})
    )

    classe = forms.ChoiceField(
        choices=Candidat.CLASSE_CHOICES,
        label="Classe",
        widget=forms.Select(attrs={'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-purple-500'})
    )

    date_naissance = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label="Date de naissance"
    )

    class Meta:
        model = Candidat
        fields = ['classe', 'prenom', 'nom', 'date_naissance', 'lieu_naissance', 'code_ecole']
        widgets = {
            'prenom': forms.TextInput(attrs={'placeholder': 'Prénom'}),
            'nom': forms.TextInput(attrs={'placeholder': 'Nom'}),
            'lieu_naissance': forms.TextInput(attrs={'placeholder': 'Lieu de naissance'}),
        }

    def clean_code_ecole(self):
        code = self.cleaned_data.get('code_ecole').upper()
        try:
            ecole = Ecole.objects.get(code_acces=code)
        except Ecole.DoesNotExist:
            raise ValidationError("Code école invalide.")
        
        # Vérification de la limite de 5 candidats pour la classe choisie
        classe = self.cleaned_data.get('classe')
        if classe and ecole.candidats_inscrits(classe) >= ecole.max_candidats_par_classe:
            raise ValidationError(f"L'école {ecole.nom} a déjà atteint le maximum de 5 candidats en {classe}.")
        
        return ecole

    def save(self, commit=True):
        # Remplacer le code_ecole par l'objet Ecole
        self.instance.ecole = self.cleaned_data['code_ecole']
        return super().save(commit=commit)
