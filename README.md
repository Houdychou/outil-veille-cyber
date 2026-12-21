# Outil de veille cybersécurité

> Application Python/Flask de veille cybersécurité : avis et alertes du CERT-FR (API JSON) et actualités BleepingComputer (flux RSS), avec recherche, filtres et tri.

Projet académique individuel — Bachelor Cybersécurité, deuxième année.

**Démo en ligne :** https://outil-veille-cyber.onrender.com/

## Présentation

Ce projet a été réalisé pour suivre l'actualité de la cybersécurité depuis une seule page, en particulier les avis et alertes publiés par le CERT-FR.

L'application récupère les 50 derniers avis et les 50 dernières alertes du CERT-FR, ainsi que les derniers articles de BleepingComputer, puis les affiche de manière claire et lisible.

## Fonctionnalités

- Récupération des 50 derniers avis et des 50 dernières alertes du CERT-FR (API JSON).
- Récupération des derniers articles de BleepingComputer (flux RSS).
- Affichage du titre, de la date et du lien de chaque publication, ainsi que de la référence CERT-FR pour les avis et alertes.
- Recherche dans les titres.
- Filtre Tous / Avis / Alertes / Actus.
- Tri par date (plus récent ou plus ancien).
- Compteur de résultats et message « Aucun résultat trouvé ».
- Bouton de réinitialisation.

## Fonctionnement

1. Au démarrage, l'application interroge l'API JSON du CERT-FR (avis et alertes) et le flux RSS de BleepingComputer.
2. Les avis et alertes sont triés par date de révision, du plus récent au plus ancien, et leurs dates sont mises au format JJ/MM/AAAA.
3. Flask transmet les données au template HTML, qui affiche chaque publication sous forme de carte.
4. La recherche, les filtres et le tri sont réalisés en JavaScript directement dans le navigateur.

### Structure du dépôt

| Fichier ou dossier | Rôle |
|---|---|
| `app.py` | Récupération des données CERT-FR et RSS, route Flask |
| `templates/index.html` | Page web, recherche, filtres et tri (JavaScript) |
| `static/main.css` | Mise en forme de l'interface |
| `requirements.txt` | Dépendances Python |
| `IA.md` | Trace des contributions de l'intelligence artificielle |

## Technologies utilisées

- Python
- Flask
- Requests
- Feedparser
- HTML / CSS / JavaScript
- API JSON du CERT-FR
- Flux RSS
- Gunicorn et Render (déploiement)
- Git et GitHub

## Installation

Cloner le dépôt GitHub, puis installer les dépendances :

```bash
git clone https://github.com/Houdychou/outil-veille-cyber.git
cd outil-veille-cyber
pip install -r requirements.txt
```

Aucune clé API n'est nécessaire : les sources utilisées sont publiques.

## Lancement

En local :

```bash
flask --app app run
```

Accéder ensuite à l'application depuis un navigateur :

http://127.0.0.1:5000

En production (Render), l'application est lancée avec Gunicorn :

```bash
gunicorn app:app
```

## Limites

- Les données sont récupérées une seule fois, au démarrage de l'application. Elles ne sont actualisées qu'au redémarrage suivant.
- Si le CERT-FR ou BleepingComputer est indisponible au démarrage, l'application ne peut pas se lancer correctement.
- La recherche porte uniquement sur les titres.
- Sur l'offre gratuite de Render, le premier chargement peut être lent après une période d'inactivité.

## Perspectives d'amélioration

- Actualiser les données périodiquement, avec un cache.
- Gérer les erreurs lorsqu'une source est indisponible.
- Étendre la recherche aux références CERT-FR.
- Ajouter d'autres sources de veille.

## Utilisation de l'intelligence artificielle

Les contributions de l'intelligence artificielle au développement du projet sont documentées dans le fichier `IA.md`.

## État du projet

Application fonctionnelle, déployée sur Render.
