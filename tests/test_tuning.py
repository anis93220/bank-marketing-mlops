import pytest

from mlops_projet.models.pipeline import MODELES, build_pipeline
from mlops_projet.models.tuning import GRILLES, rechercher


@pytest.mark.parametrize("model", MODELES)
def test_grille_valide(model: str) -> None:
    parametres = {nom: valeurs[0] for nom, valeurs in GRILLES[model].items()}
    build_pipeline(model).set_params(**parametres)


def test_recherche_hyperparametres(jeu) -> None:
    X, y = jeu
    recherche = rechercher("logreg", "standard", X, y)
    assert recherche.best_params_["modele__C"] in GRILLES["logreg"]["modele__C"]
