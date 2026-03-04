from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, MultiFieldPanel


class ReproducteursPage(Page):
    """Page listing tous les reproducteurs."""

    main_title = models.TextField(
        default="Reproducteurs",
        help_text="Titre principal affiché dans le hero (Entrée pour retour à la ligne)",
    )
    intro = models.CharField(
        max_length=500,
        blank=True,
        help_text="Texte d'introduction (optionnel)",
    )

    content_panels = Page.content_panels + [
        FieldPanel("main_title"),
        FieldPanel("intro"),
    ]

    subpage_types = ["reproducteurs.ReproducteurPage"]

    def get_context(self, request):
        context = super().get_context(request)
        context["reproducteurs"] = (
            ReproducteurPage.objects.live().child_of(self)
        )
        return context

    class Meta:
        verbose_name = "Page Reproducteurs"


class ReproducteurPage(Page):
    """Page détail d'un reproducteur."""

    SEXE_CHOICES = [
        ("M", "Mâle"),
        ("F", "Femelle"),
    ]

    # Infos principales
    nom_affixe = models.CharField(
        max_length=255, blank=True, help_text="Nom d'affixe du chien"
    )
    age = models.PositiveIntegerField(null=True, blank=True, help_text="Âge en années")
    sexe = models.CharField(
        max_length=1, choices=SEXE_CHOICES, default="M", help_text="Sexe"
    )
    description = RichTextField(blank=True, help_text="Texte libre (santé, titres...)")

    # Photo principale
    photo = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text="Photo du reproducteur",
    )

    # Lien LOFSELECT
    lofselect_url = models.URLField(
        blank=True, help_text="URL de la fiche LOFSELECT (cliquable sur la photo)"
    )

    # Statuts
    ne_elevage = models.BooleanField(
        default=False, verbose_name="Né à l'élevage"
    )
    importe = models.BooleanField(
        default=False, verbose_name="Importé"
    )
    disponible_saillie = models.BooleanField(
        default=False, verbose_name="Disponible pour saillie"
    )

    # Père
    pere_nom = models.CharField(max_length=255, blank=True, help_text="Nom du père")
    pere_photo = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text="Photo du père",
    )
    pere_page = models.ForeignKey(
        "reproducteurs.ReproducteurPage",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="enfants_pere",
        help_text="Lien vers la page du père (si présent sur le site)",
    )

    # Mère
    mere_nom = models.CharField(max_length=255, blank=True, help_text="Nom de la mère")
    mere_photo = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text="Photo de la mère",
    )
    mere_page = models.ForeignKey(
        "reproducteurs.ReproducteurPage",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="enfants_mere",
        help_text="Lien vers la page de la mère (si présente sur le site)",
    )

    content_panels = Page.content_panels + [
        MultiFieldPanel(
            [
                FieldPanel("nom_affixe"),
                FieldPanel("age"),
                FieldPanel("sexe"),
                FieldPanel("description"),
                FieldPanel("photo"),
                FieldPanel("lofselect_url"),
                FieldPanel("ne_elevage"),
                FieldPanel("importe"),
                FieldPanel("disponible_saillie"),
            ],
            heading="Informations du reproducteur",
        ),
        MultiFieldPanel(
            [
                FieldPanel("pere_nom"),
                FieldPanel("pere_photo"),
                FieldPanel("pere_page"),
            ],
            heading="Père",
        ),
        MultiFieldPanel(
            [
                FieldPanel("mere_nom"),
                FieldPanel("mere_photo"),
                FieldPanel("mere_page"),
            ],
            heading="Mère",
        ),
    ]

    parent_page_types = ["reproducteurs.ReproducteursPage"]
    subpage_types = []

    class Meta:
        verbose_name = "Reproducteur"
