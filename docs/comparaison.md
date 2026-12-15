# Comparaison des modèles

## Résultats PR AUC (CV)

| Modèle | Standard | Robust | MinMax |
|---|---|---|---|
| LogReg | 0.390 | 0.390 | 0.390 |
| HGB | 0.430 | 0.430 | 0.430 |
| RF | 0.417 | 0.417 | 0.417 |
| KNN | 0.337 | 0.317 | 0.351 |

## Meilleurs hyperparamètres

- LogReg : C = 1.
- HGB : learning_rate = 0.05, max_depth = None.
- RF : max_depth = None, min_samples_leaf = 5.
- KNN : k = 100 pour Standard et MinMax, k = 50 pour Robust.

## Questions

### 1. Quel modèle est le plus influencé par la normalisation ?

HGB et Random Forest ne sont pas influencés par la normalisation, car ils utilisent des arbres de décision basés sur des seuils.

La régression logistique utilise des poids. Ses résultats restent ici identiques à trois décimales.

KNN est le plus influencé, car il utilise les distances entre les individus. La normalisation modifie ces distances.

### 2. Pourquoi KNN est-il moins bon avec RobustScaler ?

La variable pdays possède un premier et un troisième quartile égaux à -1. Son écart interquartile est donc nul. RobustScaler utilise alors un facteur de division égal à 1, ce qui laisse de grands écarts entre les valeurs. Cela perturbe les distances utilisées par KNN et peut expliquer son score plus faible.

### 3. Pourquoi tester d'autres valeurs de k ?

Le meilleur k est 100, qui est la plus grande valeur testée avec StandardScaler. Il faut donc élargir la grille en essayant par exemple 150, 200 et 300 pour vérifier si le score peut encore augmenter.

### 4. Pourquoi chercher les hyperparamètres uniquement sur le train ?

On utilise le train pour apprendre et régler les modèles, la validation pour choisir le modèle et son seuil de décision, et le test pour mesurer ses performances finales sur des données jamais utilisées pour ces choix.


## Comparaison des modèles avec MLflow

### Quel modèle choisissons-nous et pourquoi ?

Nous choisissons le modèle HGB car il possède le coût de validation le plus faible, avec 28 435 €. Il possède également le meilleur score CV PR-AUC, avec environ 0,426. C'est donc le modèle le plus intéressant pour la banque.

### Pourquoi choisir sur cout_val et pas sur cout_test ?

Les données de validation permettent de choisir le meilleur modèle. Les données de test doivent uniquement servir à évaluer ses performances finales sur des données non utilisées pour sa sélection. Cela permet d'éviter de biaiser les résultats.


## TP4 - Registre de modèles

### 1. Pourquoi l'API de la séance 5 chargera-t-elle @champion, et non version 2 ?

L'alias @champion permet de charger le meilleur modèle sélectionné sans modifier le code de l'API lorsqu'on change de version.

### 2. Pourquoi le challenger doit-il être un autre type de modèle ?

Le challenger doit être différent du champion pour avoir une autre méthode de prédiction et une solution de secours si le champion devient moins performant.