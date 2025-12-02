from django.db import models

class Party(models.Model):
    # Requisito: fiestas tienen name y attendants 
    name = models.CharField(max_length=100)
    attendants = models.IntegerField()

    def __str__(self):
        return self.name

class Animatronic(models.Model):
    # Opciones para el select
    ANIMAL_CHOICES = [
        ('BE', 'Bear'),
        ('CH', 'Chicken'),
        ('BU', 'Bunny'),
        ('FO', 'Fox'),
    ]

    # Campo 1: Name
    name = models.CharField(
        max_length=50,
        verbose_name="Name" 
    )

    # Campo 2: Animal type
    animal = models.CharField(
        max_length=2, 
        choices=ANIMAL_CHOICES, 
        verbose_name="Animal type" 
    )

    # Campo 3: Build date 
    build_date = models.DateField(
        verbose_name="Build date" 
    )

    # Campo 4: Decommissioned 
    decommissioned = models.BooleanField(
        default=False, 
        verbose_name="Decommissioned" 
    )

    # Campo 5: Parties
    parties = models.ManyToManyField(
        Party, 
        blank=True, # No obligatorio 
        verbose_name="Parties" 
    )

    def __str__(self):
        return self.name