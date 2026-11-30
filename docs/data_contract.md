# Contrat de données : Bank Marketing

- **Producteur** : équipe CRM de la banque
- **Consommateur** : pipeline `mlops_projet`
- **Format** : CSV, séparateur `;`, exactement 17 colonnes
- **Fréquence** : un fichier après chaque campagne
- **Version** : 1.0

## Règles principales
- age entre 18 et 100 ; y vaut `yes` ou `no`
- catégories dans la liste connue (`unknown` autorisé)
- balance sans limite (un solde peut être négatif)
- campaign entre 1 et 100 contacts par client pendant la campagne. Cette limite permet de   détecter les erreurs de comptage et les valeurs aberrantes.
- Détail complet : `src/mlops_projet/data/schema.py`
- duration entre 0 et 7200 secondes afin de détecter les durées d'appel anormalement élevées.

## Si le contrat n'est pas respecté
Le pipeline s'arrête, on n'entraîne pas, et on prévient le producteur.