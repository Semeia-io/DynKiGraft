T = {
    "app_title": {"fr": "DynKiGraft", "en": "DynKiGraft"},
    "app_sub": {
        "fr": "Greffe rénale · modèle conjoint longitudinal–survie · jmrespy · Sêmeia Datalab",
        "en": "Kidney transplant · joint longitudinal–survival model · jmrespy · Sêmeia Datalab",
    },
    "ruo": {
        "fr": "<b>Research Use Only.</b> Outil de recherche, non destiné au diagnostic ni à la décision "
        "thérapeutique. Ne saisissez aucune donnée identifiante. Modèle Dynkigraft (rejet / échec de greffe rénale), "
        "non validé pour un usage clinique.",
        "en": "<b>Research Use Only.</b> Research tool, not intended for diagnosis or treatment decisions. "
        "Do not enter identifying data. Dynkigraft model (kidney graft rejection / failure), not validated for "
        "clinical use.",
    },
    "abstract_title": {"fr": "Résumé", "en": "Abstract"},
    "abstract_md": {
        "fr": "L'outil DynKiGraft (Dynamic predictions of Kidney Graft failure) est un outil de prédiction "
        "dynamique du risque d'échec de greffe rénale sur une fenêtre de prédiction de 5 ans. Un "
        "<a href='https://pubmed.ncbi.nlm.nih.gov/41074699/' target='_blank' rel='noopener'>modèle conjoint à "
        "effets aléatoires partagés</a> pour données longitudinales multivariées et données de survie en "
        "compétition a été estimé à partir des données de la cohorte française "
        "<a href='https://www.divat.fr' target='_blank' rel='noopener'>DIVAT</a>. Il relie trois marqueurs "
        "longitudinaux — créatinine sérique, protéinurie et DSA anti-HLA de classe II — aux covariables "
        "disponibles à la greffe afin de prédire le retour en dialyse d'un patient receveur de rein, en "
        "considérant le décès avec un greffon fonctionnel comme un risque concurrent (article à paraître). "
        "Cet outil prédictif dynamique se met à jour à chaque nouvelle mesure d'un des marqueurs "
        "longitudinaux. Il a été développé et validé selon les recommandations TRIPOD et s'applique aux "
        "patients adultes vivants à un an post-greffe, receveurs d'un rein seul pour la première ou deuxième "
        "fois d'un donneur décédé à cœur battant, et maintenus sous Tacrolimus et Mycophénolate.",
        "en": "The DynKiGraft tool (Dynamic predictions of Kidney Graft failure) is a dynamic prediction "
        "tool for the risk of kidney graft failure over a 5-year prediction window. A "
        "<a href='https://pubmed.ncbi.nlm.nih.gov/41074699/' target='_blank' rel='noopener'>shared "
        "random-effects joint model</a> for multivariate longitudinal data and competing-risks survival data "
        "was estimated from the French <a href='https://www.divat.fr' target='_blank' rel='noopener'>DIVAT</a> "
        "cohort. It links three longitudinal markers — serum creatinine, proteinuria and anti-HLA class II "
        "DSA — to covariates available at transplantation in order to predict return to dialysis in a kidney "
        "transplant recipient, treating death with a functioning graft as a competing risk (paper "
        "forthcoming). This dynamic prediction tool updates with each new measurement of one of the "
        "longitudinal markers. It was developed and validated according to the TRIPOD recommendations and "
        "applies to adult patients alive at one year post-transplant, recipients of a kidney-only transplant "
        "for the first or second time from a heart-beating deceased donor, and maintained on Tacrolimus and "
        "Mycophenolate.",
    },
    "patient_ref": {"fr": "Patient de référence (manuscrit)", "en": "Reference patient (manuscript)"},
    "current_curve": {"fr": "Saisie actuelle", "en": "Current input"},
    "ref_curve": {"fr": "État par défaut (papier)", "en": "Default state (paper)"},
    "trend_curve": {"fr": "Tendance du marqueur (⋯ prévision)", "en": "Marker trend (⋯ forecast)"},
    "sec_patient": {"fr": "Dossier médical à 1 an post-greffe", "en": "Medical record at 1 year post-transplant"},
    "sec_followup": {"fr": "Données de suivi après 1 an post-greffe", "en": "Follow-up data after 1 year post-transplant"},
    "sec_pred": {"fr": "Paramètres de prédiction", "en": "Prediction settings"},
    "ref_table_header": {
        "fr": "Patient de référence du manuscrit · lecture seule",
        "en": "Reference patient from the manuscript · read-only",
    },
    "editable_table_header": {
        "fr": "✏️ Vos données · modifiables — ajoutez ou changez des visites",
        "en": "✏️ Your data · editable — add or change visits",
    },
    "read_title": {"fr": "Comment lire ce graphe", "en": "How to read this chart"},
    "read_body": {
        "fr": "La courbe du bas indique la probabilité que le patient subisse un échec de greffe au cours des "
        "années qui suivent la date de prédiction. Ce risque ne fait que s'accumuler avec le temps : la courbe "
        "ne peut donc que monter.",
        "en": "The bottom curve shows the probability that the patient experiences graft failure over the years "
        "following the prediction time. This risk can only accumulate over time, so the curve can only rise.",
    },
    "patient_help": {
        "fr": "Covariables de baseline, en unités cliniques (âge en années, créatinine en µmol/L).",
        "en": "Baseline covariates, in clinical units (age in years, creatinine in µmol/L).",
    },
    "binaries": {"fr": "Antécédents et évènements (oui / non)", "en": "History and events (yes / no)"},
    "followup_help": {
        "fr": "Une ligne par visite. Temps en années depuis M12. Créatinine en µmol/L, protéinurie en g/L, "
        "DSA anti-HLA II > 2000 à 0 ou 1. Une cellule vide = marqueur non mesuré à cette visite.",
        "en": "One row per visit. Time in years since M12. Creatinine in µmol/L, proteinuria in g/L, anti-HLA II "
        "DSA > 2000 as 0 or 1. Empty cell = marker not measured at that visit.",
    },
    "time": {"fr": "Temps (ans)", "en": "Time (yrs)"},
    "event": {"fr": "Évènement d'intérêt", "en": "Event of interest"},
    "landmark": {"fr": "Date de prédiction t (années)", "en": "Prediction time t (years)"},
    "landmark_help": {
        "fr": "Seules les visites jusqu'à t sont utilisées. Déplacez t pour voir la prédiction se mettre à jour.",
        "en": "Only visits up to t are used. Move t to see the prediction update.",
    },
    "horizon": {"fr": "Horizon Δ (années)", "en": "Horizon Δ (years)"},
    "compute": {"fr": "Calculer", "en": "Compute"},
    "tab_pred": {"fr": "Prédiction", "en": "Prediction"},
    "tab_data": {"fr": "Données utilisées", "en": "Data used"},
    "tab_about": {"fr": "À propos du modèle", "en": "About the model"},
    "not_computed": {"fr": "Renseignez le patient pour afficher la prédiction.",
                     "en": "Fill in the patient to display the prediction."},
    "recomputing": {"fr": "Recalcul…", "en": "Recomputing…"},
    "stale": {"fr": "Les entrées ont changé depuis le dernier calcul.", "en": "Inputs changed since last computation."},
    "risk_at": {"fr": "risque à t + {d} an{s}", "en": "risk at t + {d} yr{s}"},
    "score_eyebrow": {"fr": "Risque à 5 ans", "en": "5-year risk"},
    "score_caption": {"fr": "Probabilité cumulée sur les 5 ans suivant la date de prédiction t = {t:.1f} an{s}",
                      "en": "Cumulative probability over the 5 years following the prediction time t = {t:.1f} yr{s}"},
    "score_note": {"fr": "Horizon de validation du modèle (TRIPOD)",
                   "en": "Model's validated horizon (TRIPOD)"},
    "compute_time": {"fr": "temps de calcul", "en": "computation time"},
    "plot_title": {"fr": "Probabilité cumulée de {evt} après t = {t:.1f} an{s}",
                   "en": "Cumulative probability of {evt} after t = {t:.1f} yr{s}"},
    "observed": {"fr": "{marker} observée", "en": "Observed {marker}"},
    "ignored": {"fr": "Visites après t (non utilisées)", "en": "Visits after t (not used)"},
    "cif": {"fr": "Probabilité cumulée", "en": "Cumulative probability"},
    "cif_prob": {"fr": "Probabilité (0–1)", "en": "Probability (0–1)"},
    "ci": {"fr": "IC 95 %", "en": "95% CI"},
    "ci_toggle": {"fr": "Intervalle de confiance (Monte-Carlo)", "en": "Confidence interval (Monte-Carlo)"},
    "ci_help": {
        "fr": "Simule l'incertitude des paramètres du modèle par Monte-Carlo (calcul plus lent) et "
        "affiche une bande IC 95 % autour de la courbe de risque.",
        "en": "Simulates the model's parameter uncertainty by Monte-Carlo (slower) and shows a 95% CI "
        "band around the risk curve.",
    },
    "time_axis": {"fr": "Années depuis M12", "en": "Years since M12"},
    "download": {"fr": "Télécharger les prédictions (CSV)", "en": "Download predictions (CSV)"},
    "err_markers": {
        "fr": "Chaque marqueur doit avoir au moins une mesure avant t : {m}.",
        "en": "Each marker needs at least one measurement before t: {m}.",
    },
    "err_model": {"fr": "Erreur pendant le calcul : {e}", "en": "Error during computation: {e}"},
    "err_nan": {
        "fr": "Prédiction hors domaine (résultat non défini). Vérifiez que les valeurs saisies sont "
        "physiologiquement plausibles (une créatinine ou un âge extrême peut faire diverger le modèle).",
        "en": "Out-of-range prediction (undefined result). Check that the entered values are physiologically "
        "plausible (an extreme creatinine or age can make the model diverge).",
    },
    "spinner": {"fr": "Calcul de la prédiction…", "en": "Computing prediction…"},
    "footer": {"fr": "Research Use Only · Prototype Sêmeia Datalab · jmrespy", "en": "Research Use Only · Sêmeia Datalab prototype · jmrespy"},
    "about_md": {
        "fr": """
**Modèle.** Dynkigraft — modèle conjoint à effets aléatoires partagés (jmrespy), risque de base de Weibull,
risques concurrents cause-spécifiques : **échec du greffon** (retour en dialyse) et **décès** (greffon
fonctionnel). Trois marqueurs longitudinaux liés au risque par leur valeur courante : log-créatinine et
log-protéinurie (modèles linéaires mixtes, axe `Tsuivi_PostM12`) et MFI anti-HLA de classe II (axe
`Timmun_PostM12`). Covariables de baseline : âge du receveur et du donneur, créatinine à 3 mois et du
donneur, type de donneur, anti-HLA II à J0, greffe avant 2008, antécédents cardio-vasculaire et de diabète,
reprise de fonction retardée, rejet dans la 1re année, technique d'épuration.

**Prédiction.** Probabilité de survenue de l'évènement entre *t* et *t + Δ*, sachant le patient sans
évènement à *t* et compte tenu de toutes les mesures disponibles jusqu'à *t*. Sans simulation, les effets
aléatoires sont fixés à leur mode a posteriori ; avec simulation, l'IC 95 % est obtenu par Monte-Carlo sur
les paramètres et les effets aléatoires.

**Unités de saisie.** Saisie en **unités cliniques**, converties automatiquement vers l'espace du modèle
d'après le code des auteurs (`fit_JM_10.py` / `pred_JM_10_test.py`) : standardisation sans centrage
(`x / écart-type`, diviseurs 14,39 / 16,26 / 53,22 / 60,04 pour âge receveur/donneur et créatinine 3 mois/
donneur) ; `log(créatinine)`, `log(protéinurie + 1)` ; DSA anti-HLA II > 2000 en binaire ; temps en années.

**À confirmer.** Unités créatinine (µmol/L supposé) et protéinurie (g/L supposé) ; nature exacte de
`antiClassII_jour` (utilisée brute) ; libellés des classes 2/3 de la technique d'épuration.

**Limites.** Modèle de démonstration, non validé pour un usage clinique. Research Use Only.
""",
        "en": """
**Model.** Dynkigraft — shared random-effects joint model (jmrespy), Weibull baseline hazard, cause-specific
competing risks: **graft failure** (return to dialysis) and **death** (functioning graft). Three longitudinal
markers linked to the hazard through their current value: log-creatinine and log-proteinuria (linear mixed
models, `Tsuivi_PostM12` axis) and anti-HLA class II MFI (`Timmun_PostM12` axis). Baseline covariates:
recipient and donor age, creatinine at 3 months and donor creatinine, donor type, anti-HLA II at day 0,
transplant before 2008, cardiovascular and diabetes history, delayed graft function, rejection within the
first year, dialysis technique.

**Prediction.** Probability of the event between *t* and *t + Δ*, given the patient is event-free at *t* and
all measurements available up to *t*. Without simulation, random effects are set to their posterior mode;
with simulation, the 95% CI is obtained by Monte Carlo over parameters and random effects.

**Input units.** Inputs are in **clinical units**, converted automatically to model space following the
authors' code (`fit_JM_10.py` / `pred_JM_10_test.py`): standardization without centering (`x / SD`, divisors
14.39 / 16.26 / 53.22 / 60.04 for recipient/donor age and 3-month/donor creatinine); `log(creatinine)`,
`log(proteinuria + 1)`; anti-HLA II DSA > 2000 as binary; time in years.

**To confirm.** Creatinine (assumed µmol/L) and proteinuria (assumed g/L) units; exact nature of
`antiClassII_jour` (used raw); labels of dialysis classes 2/3.

**Limitations.** Demonstration model, not validated for clinical use. Research Use Only.
""",
    },
}


def t(key: str, lang: str, **kw) -> str:
    s = T.get(key, {}).get(lang, key)
    return s.format(**kw) if kw else s
