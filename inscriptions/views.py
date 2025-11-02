from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import InscriptionForm
from .models import Candidat

def inscription_view(request):
    """
    Vue principale pour l'inscription des candidats.
    Affiche le formulaire, gère la validation et l'enregistrement.
    """
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            candidat = form.save()
            # Rediriger vers la page de confirmation avec l'identifiant unique
            return redirect('inscriptions:confirmation', candidat_id=candidat.id)
        else:
            # Affiche les erreurs du formulaire
            messages.error(request, "Veuillez corriger les erreurs ci-dessous.")
    else:
        form = InscriptionForm()

    return render(request, 'inscriptions/formulaire.html', {'form': form})


def confirmation_view(request, candidat_id):
    """
    Page de confirmation après inscription.
    Affiche le récapitulatif du candidat et son identifiant unique.
    """
    try:
        candidat = Candidat.objects.get(id=candidat_id)
    except Candidat.DoesNotExist:
        messages.error(request, "Candidat non trouvé.")
        return redirect('inscription')

    return render(request, 'inscriptions/confirmation.html', {'candidat': candidat})
