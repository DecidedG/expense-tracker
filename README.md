# Expense Tracker CLI

Suivi de budget en ligne de commande, écrit en Python. Projet personnel en cours.

## Fonctionnalités

- Saisie du solde, du revenu mensuel et du jour de paie au premier lancement
- Ajout de transactions et affichage de l'historique
- Dépenses mensuelles récurrentes (ajout, suppression, liste)
- Modification du revenu
- Sauvegarde dans un fichier JSON local

L'export CSV et les graphiques figurent dans le menu, mais ne sont pas encore développés.

## Lancer le programme

Python 3 suffit, sans bibliothèque à installer.

```bash
git clone https://github.com/DecidedG/expense-tracker.git
cd expense-tracker
python main.py
```

Le fichier `data.json` est créé au premier lancement et reste sur votre machine.
