from django.db import models
from django.core.exceptions import ValidationError

class Ecole(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    code_acces = models.CharField(max_length=20, unique=True)
    max_candidats_par_classe = models.PositiveIntegerField(default=5)

    def __str__(self):
        return f"{self.nom} ({self.code_acces})"

    def candidats_inscrits(self, classe):
        """Retourne le nombre actuel de candidats inscrits pour une classe donnée."""
        return self.candidat_set.filter(classe=classe).count()

    def places_restantes(self, classe):
        """Retourne le nombre de places restantes pour une classe donnée."""
        return max(0, self.max_candidats_par_classe - self.candidats_inscrits(classe))


class Candidat(models.Model):
    CLASSE_CHOICES = [
        ('1ère', 'Première'),
        ('Tle', 'Terminale'),
    ]

    prenom = models.CharField(max_length=50)
    nom = models.CharField(max_length=50)
    classe = models.CharField(max_length=10, choices=CLASSE_CHOICES)
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=100)
    ecole = models.ForeignKey(Ecole, on_delete=models.CASCADE)
    identifiant = models.CharField(max_length=50, unique=True, blank=True, editable=False)

    def __str__(self):
        return f"{self.prenom} {self.nom} - {self.identifiant}"

    def save(self, *args, **kwargs):
        # Vérifier si l'école a déjà atteint le maximum pour la classe du candidat
        if not self.pk:  # seulement lors de la création
            if self.ecole.candidats_inscrits(self.classe) >= self.ecole.max_candidats_par_classe:
                raise ValidationError(f"L'école {self.ecole.nom} a déjà atteint le maximum de 5 candidats en {self.classe}.")

            # Générer l'identifiant unique personnalisé
            initials = f"{self.prenom[0].upper()}{self.nom[0].upper()}"
            code_ecole = self.ecole.code_acces.upper()
            classe_code = "1P" if self.classe == "1ère" else "TL"

            # Calculer le numéro séquentiel pour cette classe dans cette école
            prochain_num = self.ecole.candidats_inscrits(self.classe) + 1
            numero = str(prochain_num).zfill(3)  # ex: 001, 002, 003...

            self.identifiant = f"{initials}-{code_ecole}-{classe_code}-{numero}"

        super().save(*args, **kwargs)
