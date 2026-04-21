# from django.db import transaction

from .models import Module

# @transaction.atomic
def seed_data():
    data = [
        {'name': 'URL Shortener', 'description': 'Raccourcir et gérer des liens'},
        {'name': 'Wallet', 'description': 'Gestion du solde et transferts'},
        {'name': 'Marketplace + Stock Manager', 'description': 'Gestion de produits et commandes'},
        {'name': 'Time Tracker', 'description': 'Suivi du temps et sessions'},
        {'name': 'Investment Tracker', 'description': "Suivi du portefeuille d'investissement"},
    ]

    for item in data:
        Module.objects.create(**item)

# Appeler la fonction
seed_data()