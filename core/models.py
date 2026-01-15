from django.db import models

# Create your models here.
from django.db import models


from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLES = [
        ('ADMIN', 'Administrateur'),
        ('AGRICULTEUR', 'Agriculteur'),
    ]
    role = models.CharField(max_length=20, choices=ROLES, default='AGRICULTEUR')

    def __str__(self):
        return f"{self.username} ({self.role})"



# Model to represent an Agriculteur (Farmer) profile

class Agriculteur(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="agriculteur_profile")
    telephone = models.CharField(max_length=20)
    localisation = models.CharField(max_length=255)
    superficie_totale = models.FloatField(help_text="Superficie totale des terres en hectares", null=True, blank=True)
    type_agriculture = models.CharField(max_length=100, choices=[
        ('BIO', 'Agroécologique / Bio'),
        ('CONV', 'Conventionnelle')
    ])
    date_inscription = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


# Model to represent a Farm associated with an Agriculteur


class Ferme(models.Model):
    agriculteur = models.ForeignKey(Agriculteur, on_delete=models.CASCADE, related_name="fermes")
    nom = models.CharField(max_length=150)
    localisation = models.CharField(max_length=255)
    superficie = models.FloatField(help_text="Superficie en hectares")
    irrigation = models.BooleanField(default=False)
    sol_type = models.CharField(max_length=100, blank=True, null=True)
    date_creation = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom} ({self.agriculteur})"

# Model to represent a Culture (Crop) planted in a Farm

class Culture(models.Model):
    ferme = models.ForeignKey(Ferme, on_delete=models.CASCADE, related_name="cultures")
    nom = models.CharField(max_length=100)
    saison = models.CharField(max_length=100, choices=[
        ('HIVERNAGE', 'Hivernage'),
        ('SECHE', 'Saison sèche'),
        ('TOUTE_ANNEE', 'Toute l’année')
    ])
    date_plantation = models.DateField()
    date_recolte_prevue = models.DateField(null=True, blank=True)
    rendement_estime = models.FloatField(help_text="Rendement prévu en kg", null=True, blank=True)

    def __str__(self):
        return f"{self.nom} - {self.ferme.nom}"


# Model to represent a Recommandation (Recommendation) for a Culture


class Recommandation(models.Model):
    culture = models.ForeignKey(Culture, on_delete=models.CASCADE, related_name="recommandations")
    contenu = models.TextField()
    date_creation = models.DateTimeField(auto_now_add=True)
    niveau_priorite = models.CharField(max_length=50, choices=[
        ('BASSE', 'Basse'),
        ('MOYENNE', 'Moyenne'),
        ('HAUTE', 'Haute')
    ])

    def __str__(self):
        return f"Recommandation pour {self.culture.nom} ({self.niveau_priorite})"



# Model to represent a Weather Alert for an Agriculteur



class AlerteMeteo(models.Model):
    agriculteur = models.ForeignKey(Agriculteur, on_delete=models.CASCADE, related_name="alertes")
    titre = models.CharField(max_length=200)
    message = models.TextField()
    date_emission = models.DateTimeField(auto_now_add=True)
    niveau_alerte = models.CharField(max_length=50, choices=[
        ('INFO', 'Information'),
        ('AVERTISSEMENT', 'Avertissement'),
        ('DANGER', 'Danger')
    ])
    localisation = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.titre} - {self.niveau_alerte}"



# Model to represent Feedback from an Agriculteur on a Recommandation

class Feedback(models.Model):
    agriculteur = models.ForeignKey(Agriculteur, on_delete=models.CASCADE, related_name="feedbacks")
    recommandation = models.ForeignKey(Recommandation, on_delete=models.CASCADE, related_name="feedbacks")
    note = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    commentaire = models.TextField(blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback {self.note}/5 - {self.agriculteur.user.username}"
