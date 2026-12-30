# DynKiGraft · RUO demonstrator

Demonstration interface (Research Use Only) for dynamic prediction with a joint longitudinal–survival
model trained with [jmrespy](https://github.com/Semeia-io/jmrespy), built on Sêmeia's **Wiser** design
system.

Model: **Dynkigraft** (`models/Dynkigraft.sav`) — kidney graft failure. Three longitudinal markers
(creatinine, proteinuria, anti-HLA class II DSA) and two cause-specific competing risks: graft failure
(return to dialysis) and death with a functioning graft. See [`models/Dynkigraft.md`](models/Dynkigraft.md)
for the model card: inputs, encoding, assumptions and known limitations.

- Methodology: [shared random-effects joint model](https://pubmed.ncbi.nlm.nih.gov/41074699/) for
  multivariate longitudinal and competing-risks survival data (the DynKiGraft paper itself is forthcoming).
- Training data: French [DIVAT](https://www.divat.fr) cohort.

Observed compute times: about 0.3 s per prediction without simulation, about 0.3 s per Monte Carlo
simulation for the 95% CI (50 simulations ≈ 15 s).

## Structure

| File | Role |
|---|---|
| `app.py` | Streamlit interface (input, computation, charts, export) |
| `model_spec.py` | **The only file to adapt for another model**: covariates, markers, events, encoding |
| `predict.py` | Model loading, calls to `JointModel.Survfit_CIF` and `JointModel.predict_longitudinal`, no Streamlit dependency (reusable in an API) |
| `wiser.py` | Wiser tokens, component CSS, Plotly template |
| `i18n.py` | FR/EN labels |
| `.streamlit/config.toml` | Streamlit theme (colours, Inter font, radii) |
| `models/Dynkigraft.sav` | Trained model (joblib) |
| `models/Dynkigraft.md` | Model card and limitations |

## Run locally

Python 3.10 is required (versions pinned by jmrespy). `requirements.txt` installs jmrespy from GitHub,
pinned to a commit.

```bash
python3.10 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

To develop jmrespy alongside: `pip install -e ../jmrespy` after `pip install -r requirements.txt`.

## Docker

The app is self-contained: no database, no auth, no secrets, no volumes. Two compose files, following
the Belvédère pattern:

- `docker-compose.local.yml` — local development (build + port 8501);
- `docker-compose.yml` — lightweight production (image `ghcr.io/semeia-io/data-corner/dynkigraft`,
  `platform: linux/amd64`, `restart: unless-stopped`), without a reverse proxy.

**Local**:

```bash
docker compose -f docker-compose.local.yml up --build
# → http://localhost:8501
```

**Production** (build/push, then deploy the published image):

```bash
DYNKIGRAFT_VERSION=1.0.0 docker compose build
DYNKIGRAFT_VERSION=1.0.0 docker compose push
DYNKIGRAFT_VERSION=1.0.0 docker compose up -d
```

Direct build without compose:

```bash
docker build -t dynkigraft .
docker run -p 8501:8501 dynkigraft
```

## Plugging in another model

1. Train the model, then `del model.lme_object` and `joblib.dump(model, "models/my_model.sav")`.
   Add a `models/my_model.md` model card next to it.
2. In `model_spec.py`: `MODEL_PATH`, `MARKERS` (jmrespy key, input column, formula column,
   transformation), `EVENTS` (`surv_object` keys), `CONTINUOUS` / `BINARIES` / `CATEGORICALS` and
   `encode_baseline` (encoding identical to training).
3. Adapt the "Patient" form in `app.py` to the new covariates.

## Known issues with jmrespy 1.5.0

- `Survfit_CIF` uses the built-in `min(...)` on arrays and crashes as soon as more than one horizon is
  requested. Worked around in `predict.py`; upstream fix needed in `jointModel.py`: `np.minimum(...)`.
- `JointModel.Survfit` (legacy API) references an undefined `new_data` variable: use `Survfit_CIF`.
- `setup.py` does not pin PyMC: with numpy 1.24.2, `pymc==5.0.2` is required (recent versions need
  numpy ≥ 1.25).
- `lifelines==0.27.4` serialises a `formulaic.Formula`; since formulaic 1.0 this class is abstract and
  the model (pickled CoxPHFitter) no longer deserialises (`Can't instantiate abstract class Formula`).
  Pin `formulaic==0.6.6` (done in `requirements.txt`).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE) — Copyright Sêmeia (https://semeia.io).

## Disclaimer

Research Use Only. Not clinically validated; not intended for diagnosis or treatment decisions.
