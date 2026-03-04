# Who Plays With Moonlight 🐺

Site web de l'élevage de Huskies Sibériens **Who Plays With Moonlight**, développé avec Django et Wagtail CMS.

---

## Stack technique

- **Python 3.14** / **Django 6.0**
- **Wagtail 7.3** — CMS
- **Tailwind CSS v4** via `django-tailwind-cli`
- **SQLite** (développement)

---

## Pages

| Page | Description |
|---|---|
| **Accueil** | Hero avec titre animé, étoiles, fond forêt |
| **Actualités** | Timeline alternante avec titre, date, texte, image |
| **Reproducteurs** | Fiches reproducteurs avec badges et lien LOFSELECT |
| **Chiots** | Portées disponibles + mariages à venir, carrousel inline |
| **Contact** | Coordonnées, carte, section FAQ accordéon |

---

## Installation

```bash
# Cloner le repo
git clone https://github.com/natiroir/Site_WPWM.git
cd Site_WPWM

# Créer et activer l'environnement virtuel
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# Installer les dépendances
pip install -r requirements.txt

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Compiler le CSS Tailwind
python manage.py tailwind build

# Lancer le serveur
python manage.py runserver
```

Le site est accessible sur [http://localhost:8000](http://localhost:8000)  
L'admin Wagtail sur [http://localhost:8000/cms/](http://localhost:8000/cms/)

---

## Structure du projet

```
Site_WPWM/
├── home/               # Page d'accueil
├── actualites/         # Page actualités (timeline)
├── reproducteurs/      # Page reproducteurs + fiches détail
├── chiots/             # Portées, mariages, chiots
├── contact/            # Page contact + FAQ
├── search/             # Recherche Wagtail
└── wpwm/               # Settings, URLs, templates de base, context processors
```

---

## Notes

- Les binaires Tailwind CLI (`.django_tailwind_cli/`) sont exclus du repo via `.gitignore` — ils sont téléchargés automatiquement au premier `tailwind build`.
- Les fichiers media (`media/`) et la base de données (`db.sqlite3`) sont également exclus.
