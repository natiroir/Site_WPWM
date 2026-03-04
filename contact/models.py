from django.db import models
from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, InlinePanel
from modelcluster.fields import ParentalKey


class ContactPage(Page):
    subtitle = models.CharField(max_length=255, blank=True, default="Who Plays With Moonlight")

    # Section coordonnées
    coordonnees_titre = models.CharField(max_length=255, default="Nos coordonnées")
    coordonnees_intro = models.CharField(max_length=500, blank=True, default="Une question / une réservation")
    coordonnees_texte = RichTextField(blank=True)
    lieu = models.CharField(max_length=255, blank=True)
    telephone = models.CharField(max_length=50, blank=True)
    mail = models.EmailField(blank=True)
    map_embed_url = models.URLField(
        blank=True,
        help_text="URL src de l'iframe Google Maps (ex: https://www.google.com/maps/embed?pb=…)"
    )
    map_address = models.CharField(
        max_length=500,
        blank=True,
        help_text="Adresse à afficher sur la carte (ex: Rte de Salbris, 41210 Marcilly-en-Gault). Laissez vide si vous utilisez l'URL embed ci-dessus."
    )

    # Section FAQ
    faq_titre = models.CharField(max_length=255, default="FAQ")

    content_panels = Page.content_panels + [
        FieldPanel("subtitle"),
        FieldPanel("coordonnees_titre"),
        FieldPanel("coordonnees_intro"),
        FieldPanel("coordonnees_texte"),
        FieldPanel("lieu"),
        FieldPanel("telephone"),
        FieldPanel("mail"),
        FieldPanel("map_embed_url"),
        FieldPanel("map_address"),
        FieldPanel("faq_titre"),
        InlinePanel("faq_items", label="Questions / Réponses FAQ"),
    ]

    class Meta:
        verbose_name = "Page Contact"


class FAQItem(Orderable):
    page = ParentalKey(ContactPage, on_delete=models.CASCADE, related_name="faq_items")
    question = models.CharField(max_length=500)
    answer = RichTextField()

    panels = [
        FieldPanel("question"),
        FieldPanel("answer"),
    ]

    class Meta:
        verbose_name = "Question FAQ"
