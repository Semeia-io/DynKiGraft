# Dynkigraft — model card

Joint longitudinal–survival model (jmrespy) for dynamic prediction of kidney graft outcomes, served
from `Dynkigraft.sav`. Encoding lives in [`../model_spec.py`](../model_spec.py); this file documents
what the `.sav` does not carry and the assumptions made to serve it.

- Methodology: [shared random-effects joint model](https://pubmed.ncbi.nlm.nih.gov/41074699/)
  (the DynKiGraft paper itself is forthcoming).
- Training data: French [DIVAT](https://www.divat.fr) cohort.

## Outcomes

Two cause-specific competing risks (`surv_object` keys):

| Key | Event column | Meaning |
|---|---|---|
| `gf` | `Retour` | Graft failure (return to dialysis) |
| `pf` | `DecesFct` | Death with a functioning graft |

## Longitudinal markers

| Key | Model column | Time variable | Transformation from clinical input |
|---|---|---|---|
| `creat` | `log_creat` | `Tsuivi_PostM12` | `log(creat)` |
| `prot` | `log_protU_1` | `Tsuivi_PostM12` | `log(protU + 1)` |
| `mfi_2000_II` | `mfi_2000_II` | `Timmun_PostM12` | none — binary: max MFI of anti-HLA II DSA > 2000 |

## Baseline covariates

Standardised covariates (`_s`) use `with_mean=False`: division by the training standard deviation,
**without centring**.

| Column | Clinical input | Divisor |
|---|---|---|
| `ageR_s` | Recipient age (years) | 14.389882 |
| `ageD_s` | Donor age (years) | 16.257463 |
| `creat_3m_s` | Creatinine at 3 months | 53.219925 |
| `creatD_s` | Donor creatinine | 60.035091 |

Binary (0/1, used as is): `ante_2008`, `anteCardioVasc`, `anteDiab`, `delayedGraftFunc`, `Rejet_1an`,
`antiClassII_jour`.

Categorical (one-hot, first level is the reference):

- `typeD_ext`: living donor (ref.) / deceased, non-cerebrovascular (`_1`) / deceased, cerebrovascular (`_2`);
- `techEpu3cl`: pre-emptive transplant (ref.) / haemodialysis (`_2`) / peritoneal dialysis (`_3`).

Constants come from the authors' training and prediction scripts (Chabeau, `fit_JM_10.py` /
`pred_JM_10_test.py`).

## Limitations and open points

- **Not in the `.sav`.** The serialised model contains neither the standardisation constants nor the
  clinical transformations of the markers. They are hard-coded in `model_spec.py` from the authors'
  scripts; any retraining must update them there.
- **Units inferred, to confirm.** Creatinine assumed in µmol/L (French DynPG cohort); proteinuria
  reported in g/day in the manuscript (exact unit to confirm).
- **Time scale.** Model time is assumed to be in years since the M12 visit (to confirm). The interface
  enters and displays years post-transplant (`t_posttx = t_postM12 + 1`).
- **Validity window.** The model only applies from M12 onwards: visits must lie between 1 and 9 years
  post-transplant.
- **Inferred labels.** Event labels (`gf`, `pf`) and some categorical levels are inferred from the code,
  pending the codebook: in particular `techEpu3cl` classes 2/3 = haemodialysis / peritoneal dialysis.
- **`antiClassII_jour`** is used raw by the Cox model (neither logged nor standardised): only 0/1 values
  are meaningful.
- **Example patients.** Patients A and B shipped as defaults are read off Figures 5 and 6 of the
  manuscript and are approximate.
