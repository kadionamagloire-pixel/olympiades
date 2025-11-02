from django.contrib import admin
from django.http import HttpResponse
import csv
from .models import Ecole, Candidat

@admin.register(Candidat)
class CandidatAdmin(admin.ModelAdmin):
    list_display = ('prenom', 'nom', 'classe', 'identifiant', 'ecole', 'date_naissance', 'lieu_naissance')
    list_filter = ('ecole', 'classe')  # ajouter la classe pour filtrer
    search_fields = ('prenom', 'nom', 'identifiant', 'ecole__nom')

    actions = ['export_csv']

    # Action pour exporter les candidats en CSV
    def export_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="candidats.csv"'

        writer = csv.writer(response)
        # En-têtes
        writer.writerow(['Identifiant', 'Prénom', 'Nom', 'Classe', 'Date de naissance', 'Lieu de naissance', 'École'])

        for candidat in queryset:
            writer.writerow([
                candidat.identifiant,
                candidat.prenom,
                candidat.nom,
                candidat.classe,
                candidat.date_naissance,
                candidat.lieu_naissance,
                candidat.ecole.nom
            ])
        return response
    export_csv.short_description = "Exporter les candidats sélectionnés en CSV"
