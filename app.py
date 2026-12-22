
from flask import Flask, render_template
import requests
import datetime as dt
import feedparser

app = Flask(__name__)

url_avis = "https://cert.cyber.gouv.fr/avis/json/"
url_alertes = "https://cert.cyber.gouv.fr/alerte/json/"
rss_url = "https://www.bleepingcomputer.com/feed/"

duree_cache = dt.timedelta(minutes=30)
delai_erreur = dt.timedelta(minutes=2)

cache = {
    "avis": {"donnees": [], "actu": None, "tentative": None},
    "alertes": {"donnees": [], "actu": None, "tentative": None},
    "articles": {"donnees": [], "actu": None, "tentative": None}
}


def recuperer_cert(url):
    reponse = requests.get(url, timeout=10)
    reponse.raise_for_status()

    publications = sorted(
        reponse.json(),
        key=lambda x: x["last_revision_date"],
        reverse=True
    )[:50]

    for publication in publications:
        date = dt.datetime.fromisoformat(
            publication["last_revision_date"]
        )
        publication["date_tri"] = date.strftime("%Y-%m-%d")
        publication["last_revision_date"] = date.strftime("%d/%m/%Y")

    return publications


def recuperer_articles():
    reponse = requests.get(rss_url, timeout=10)
    reponse.raise_for_status()

    feed = feedparser.parse(reponse.content)

    if feed.bozo or not feed.entries:
        raise ValueError("Flux RSS invalide ou vide")

    for entry in feed.entries:
        date = dt.datetime(*entry.published_parsed[:6])
        entry["date_tri"] = date.strftime("%Y-%m-%d")
        entry["date_fr"] = date.strftime("%d/%m/%Y")

    return feed.entries


def actualiser(source, fonction):
    heure_actuelle = dt.datetime.now()
    element = cache[source]

    if element["actu"] is not None:
        if heure_actuelle - element["actu"] < duree_cache:
            return

    if element["tentative"] is not None:
        if heure_actuelle - element["tentative"] < delai_erreur:
            return

    element["tentative"] = heure_actuelle

    try:
        element["donnees"] = fonction()
        element["actu"] = dt.datetime.now()
    except Exception as erreur:
        app.logger.warning("Erreur %s : %s", source, erreur)


@app.route("/")
def render_main_page():
    actualiser("avis", lambda: recuperer_cert(url_avis))
    actualiser("alertes", lambda: recuperer_cert(url_alertes))
    actualiser("articles", recuperer_articles)

    return render_template(
        "index.html",
        avis=cache["avis"]["donnees"],
        alertes=cache["alertes"]["donnees"],
        feed=cache["articles"]["donnees"]
    )
