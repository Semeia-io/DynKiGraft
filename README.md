# DynKiGraft · Démonstrateur RUO

Interface de démonstration (Research Use Only) pour la prédiction dynamique avec un modèle conjoint
longitudinal–survie entraîné avec [jmrespy](https://github.com/Semeia-io/jmrespy), au design system
**Wiser** de Sêmeia.

Modèle : **Dynkigraft** (`models/Dynkigraft.sav`) — rejet / échec de greffe rénale.
Trois marqueurs longitudinaux (log-créatinine, log-protéinurie, MFI anti-HLA de classe II) et deux risques
concurrents cause-spécifiques : échec du greffon (retour en dialyse) et décès avec greffon fonctionnel.

Temps de calcul observés : environ 0,3 s par prédiction sans simulation, environ 0,3 s par simulation
Monte-Carlo pour l'IC 95 % (50 simulations ≈ 15 s).

> **Espace de saisie.** Le `.sav` ne contient ni les constantes de standardisation (covariables en `_s`)
> ni les transformations cliniques des marqueurs. Tant qu'elles ne sont pas renseignées dans `model_spec.py`
> (`ContinuousCov.mean/.std`, `Marker.transform`), la saisie se fait dans l'espace du modèle (z-scores,
> colonnes `log_creat` / `log_protU_1` / `mfi_2000_II`). Le passage en unités cliniques ne touche que
> `model_spec.py`.

## Structure

| Fichier | Rôle |
|---|---|
| `app.py` | Interface Streamlit (saisie, calcul, graphique, export) |
| `model_spec.py` | **Seul fichier à adapter pour un autre modèle** : covariables, marqueurs, évènements, encodage |
| `predict.py` | Chargement du modèle, appels à `JointModel.Survfit_CIF` et `JointModel.predict_longitudinal`, sans dépendance à Streamlit (réutilisable dans une API) |
| `wiser.py` | Tokens Wiser, CSS des composants, template Plotly |
| `i18n.py` | Libellés FR/EN |
| `.streamlit/config.toml` | Thème Streamlit (couleurs, police Inter, rayons) |
| `models/Dynkigraft.sav` | Modèle entraîné (joblib) |

## Lancer en local

Python 3.10 obligatoire (versions figées par jmrespy). `requirements.txt` installe jmrespy depuis
GitHub, figé sur un commit.

```bash
python3.10 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Pour développer jmrespy en parallèle : `pip install -e ../jmrespy` après le `pip install -r requirements.txt`.

## Docker

L'app est autonome : ni base, ni auth, ni secret, ni volume. Deux fichiers compose, calqués sur le
pattern Belvédère :

- `docker-compose.local.yml` — développement local (build + port 8501) ;
- `docker-compose.yml` — production allégée (image `ghcr.io/semeia-io/data-corner/dynkigraft`,
  `platform: linux/amd64`, `restart: unless-stopped`), sans reverse-proxy.

**Local** :

```bash
docker compose -f docker-compose.local.yml up --build
# → http://localhost:8501
```

**Production** (build/push puis déploiement de l'image publiée) :

```bash
DYNKIGRAFT_VERSION=1.0.0 docker compose build
DYNKIGRAFT_VERSION=1.0.0 docker compose push
DYNKIGRAFT_VERSION=1.0.0 docker compose up -d
```

Build direct sans compose :

```bash
docker build -t dynkigraft .
docker run -p 8501:8501 dynkigraft
```

## Brancher un autre modèle

1. Entraîner le modèle, puis `del model.lme_object` et `joblib.dump(model, "models/mon_modele.sav")`.
2. Dans `model_spec.py` : `MODEL_PATH`, `MARKERS` (clé jmrespy, colonne saisie, colonne de la formule,
   transformation), `EVENTS` (clés de `surv_object`), `encode_baseline` (encodage identique à l'entraînement).
3. Adapter le formulaire « Patient » de `app.py` aux nouvelles covariables.

## Points connus sur jmrespy 1.5.0

- `Survfit_CIF` utilise `min(...)` natif sur des tableaux et plante dès qu'on demande plus d'un horizon.
  Contourné dans `predict.py` ; correctif à faire en amont dans `jointModel.py` : `np.minimum(...)`.
- `JointModel.Survfit` (ancienne API) référence une variable `new_data` inexistante : utiliser `Survfit_CIF`.
- `setup.py` ne fige pas PyMC : avec numpy 1.24.2, il faut `pymc==5.0.2` (les versions récentes exigent numpy ≥ 1.25).
- `lifelines==0.27.4` sérialise une `formulaic.Formula` ; depuis formulaic 1.0 cette classe est abstraite et
  le modèle (CoxPHFitter picklé) ne se déserialise plus (`Can't instantiate abstract class Formula`). Figer
  `formulaic==0.6.6` (fait dans `requirements.txt`).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE) — Copyright Sêmeia (https://semeia.io).

## Avertissement

Research Use Only. Outil non validé cliniquement, non destiné au diagnostic ni à la décision thérapeutique.
