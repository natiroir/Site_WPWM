from reproducteurs.models import ReproducteursPage
from home.models import HomePage
from chiots.models import ChiotsPage
from contact.models import ContactPage
from actualites.models import ActualitesPage


def navigation(request):
    """Injecte les URLs de navigation dans tous les templates."""
    try:
        repro_page = ReproducteursPage.objects.live().first()
        nav_reproducteurs_url = repro_page.url if repro_page else "#"
    except Exception:
        nav_reproducteurs_url = "#"

    try:
        home_page = HomePage.objects.live().first()
        nav_accueil_url = home_page.url if home_page else "/"
    except Exception:
        nav_accueil_url = "/"

    try:
        chiots_page = ChiotsPage.objects.live().first()
        nav_chiots_url = chiots_page.url if chiots_page else "#"
    except Exception:
        nav_chiots_url = "#"

    try:
        contact_page = ContactPage.objects.live().first()
        nav_contact_url = contact_page.url if contact_page else "#"
    except Exception:
        nav_contact_url = "#"

    try:
        actu_page = ActualitesPage.objects.live().first()
        nav_actu_url = actu_page.url if actu_page else "#"
    except Exception:
        nav_actu_url = "#"

    return {
        "nav_reproducteurs_url": nav_reproducteurs_url,
        "nav_accueil_url": nav_accueil_url,
        "nav_chiots_url": nav_chiots_url,
        "nav_contact_url": nav_contact_url,
        "nav_actu_url": nav_actu_url,
    }
