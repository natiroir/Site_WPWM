from django.db import models
from modelcluster.fields import ParentalKey
from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel


# ─────────────────────────────────────────────
#  Chiot (inline dans MariagePage)
# ─────────────────────────────────────────────
class Chiot(Orderable):
    """Chiot appartenant à un mariage."""

    SEXE_CHOICES = [("M", "Mâle"), ("F", "Femelle")]
    STATUT_CHOICES = [
        ("disponible", "Disponible"),
        ("reserve", "Réservé"),
        ("vendu", "Vendu"),
    ]

    page = ParentalKey(
        "chiots.MariagePage", on_delete=models.CASCADE, related_name="chiots"
    )

    photo = models.ForeignKey(
        "wagtailimages.Image",
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    nom = models.CharField(max_length=255, blank=True, help_text="Nom du chiot")
    nom_affixe = models.CharField(max_length=255, blank=True)
    couleur_yeux = models.CharField(max_length=100, blank=True, help_text="Ex : bleu, marron, vairon")
    robe = models.CharField(max_length=100, blank=True, help_text="Ex : noir & blanc, gris")
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES, default="M")
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="disponible")

    panels = [
        FieldPanel("photo"),
        FieldPanel("nom"),
        FieldPanel("nom_affixe"),
        FieldPanel("sexe"),
        FieldPanel("couleur_yeux"),
        FieldPanel("robe"),
        FieldPanel("statut"),
    ]

    class Meta(Orderable.Meta):
        verbose_name = "Chiot"


# ─────────────────────────────────────────────
#  Page listing principale (Chiots)
# ─────────────────────────────────────────────
class ChiotsPage(Page):
    """Page principale listant les mariages disponibles et à venir."""

    main_title = models.TextField(
        default="Chiots Disponibles",
        help_text="Titre hero (Entrée pour retour à la ligne)",
    )
    subtitle = models.CharField(
        max_length=255, blank=True,
        default="Who Plays With Moonlight",
    )

    content_panels = Page.content_panels + [
        FieldPanel("main_title"),
        FieldPanel("subtitle"),
    ]

    subpage_types = ["chiots.MariagePage", "chiots.MariageAVenirPage"]

    def get_context(self, request):
        context = super().get_context(request)
        context["mariages"] = (
            MariagePage.objects.live().child_of(self).order_by("-date_naissance")
        )
        context["mariages_a_venir"] = (
            MariageAVenirPage.objects.live().child_of(self)
        )
        return context

    class Meta:
        verbose_name = "Page Chiots"


# ─────────────────────────────────────────────
#  Mariage (portée disponible)
# ─────────────────────────────────────────────
class MariagePage(Page):
    """Portée de chiots disponibles."""

    image = models.ForeignKey(
        "wagtailimages.Image",
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text="Image de présentation (ex : photo de la portée)",
    )
    nombre_males = models.PositiveIntegerField(default=0, verbose_name="Nombre de mâles")
    nombre_femelles = models.PositiveIntegerField(default=0, verbose_name="Nombre de femelles")
    date_naissance = models.DateField(null=True, blank=True, verbose_name="Date de naissance")
    prix = models.CharField(max_length=100, blank=True, help_text="Ex : 1500 €")
    description = RichTextField(blank=True)

    pere = models.ForeignKey(
        "reproducteurs.ReproducteurPage",
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="mariages_comme_pere",
        verbose_name="Père",
    )
    mere = models.ForeignKey(
        "reproducteurs.ReproducteurPage",
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="mariages_comme_mere",
        verbose_name="Mère",
    )

    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel("image"),
            FieldPanel("nombre_males"),
            FieldPanel("nombre_femelles"),
            FieldPanel("date_naissance"),
            FieldPanel("prix"),
            FieldPanel("description"),
        ], heading="Informations de la portée"),
        MultiFieldPanel([
            FieldPanel("pere"),
            FieldPanel("mere"),
        ], heading="Parents"),
        InlinePanel("chiots", label="Chiots"),
    ]

    parent_page_types = ["chiots.ChiotsPage"]
    subpage_types = []

    class Meta:
        verbose_name = "Mariage (portée disponible)"


# ─────────────────────────────────────────────
#  Mariage à venir
# ─────────────────────────────────────────────
class MariageAVenirPage(Page):
    """Mariage prévu, sans chiots encore nés."""

    image = models.ForeignKey(
        "wagtailimages.Image",
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )
    date_prevue = models.DateField(
        null=True, blank=True,
        verbose_name="Date de naissance prévue",
    )
    description = RichTextField(blank=True)

    pere = models.ForeignKey(
        "reproducteurs.ReproducteurPage",
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="mariages_avenir_pere",
        verbose_name="Père",
    )
    mere = models.ForeignKey(
        "reproducteurs.ReproducteurPage",
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="mariages_avenir_mere",
        verbose_name="Mère",
    )

    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel("image"),
            FieldPanel("date_prevue"),
            FieldPanel("description"),
        ], heading="Informations"),
        MultiFieldPanel([
            FieldPanel("pere"),
            FieldPanel("mere"),
        ], heading="Parents"),
    ]

    parent_page_types = ["chiots.ChiotsPage"]
    subpage_types = []

    class Meta:
        verbose_name = "Mariage à venir"
