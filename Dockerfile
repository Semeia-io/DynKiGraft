# Image construite depuis la racine de ce dépôt :
#   docker build -t dynkigraft .
#
# Pas de pin `--platform` ici (pour autoriser les builds arm en local). La plateforme
# de production est figée côté docker-compose.yml (service `dynkigraft`, linux/amd64).
FROM python:3.10-slim

WORKDIR /app

# Sans PYTHONUNBUFFERED, stdout est bufferisé par blocs hors TTY : les traces de
# calcul resteraient dans le tampon au lieu d'apparaître dans les logs du conteneur.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# build-essential : certaines versions figées (pymc 5.0.2, statsmodels 0.13.2…)
# peuvent n'avoir aucune wheel pour python:3.10-slim et se compiler depuis les
# sources. Conservé pour garantir un `pip install` reproductible.
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*

# Dépendances d'abord, isolées du reste du code : tant que requirements.txt ne
# change pas, Docker réutilise cette couche d'installation au lieu de tout
# réinstaller à chaque modification d'une page ou d'un module. jmrespy est installé
# ici, depuis l'archive GitHub du commit figé dans requirements.txt.
COPY requirements.txt .
RUN pip install -r requirements.txt

# Code de l'app en dernier (change le plus souvent) pour préserver le cache des
# couches précédentes. MODEL_PATH est relatif ("models/Dynkigraft.sav") : c'est
# WORKDIR=/app qui doit contenir models/, ce que garantit ce COPY.
COPY . .

EXPOSE 8501

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD python -c "import urllib.request as r; r.urlopen('http://localhost:8501/_stcore/health', timeout=3)" || exit 1

CMD ["streamlit", "run", "app.py", \
     "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]
