# Expense Tracker CLI

Suivi de budget en ligne de commande, écrit en Python. Projet personnel en cours.

## Fonctionnalités

- Saisie du solde, du revenu mensuel et du jour de paie au premier lancement
- Ajout de transactions et affichage de l'historique
- Dépenses mensuelles récurrentes, déduites du solde à leur date, avec rattrapage des mois manqués
- Export des transactions en CSV
- Graphique des dépenses par catégorie dans le terminal
- Modification du revenu
- Sauvegarde dans un fichier JSON local

## Lancer le programme

Python 3 suffit, sans bibliothèque à installer.

```bash
git clone https://github.com/DecidedG/expense-tracker.git
cd expense-tracker
python main.py
```

Le fichier `data.json` est créé au premier lancement et reste sur votre machine.

## Tests

```bash
python -m unittest
```
