from django.db import models
from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, InlinePanel
from wagtail.images import get_image_model_string
from modelcluster.fields import ParentalKey


class ActualitesPage(Page):
    main_title = models.TextField(default="Actualités")
    subtitle = models.CharField(max_length=255, blank=True, default="Who Plays With Moonlight")

    content_panels = Page.content_panels + [
        FieldPanel("main_title"),
        FieldPanel("subtitle"),
        InlinePanel("actu_items", label="Articles"),
    ]

    class Meta:
        verbose_name = "Page Actualités"


class ActuItem(Orderable):
    page = ParentalKey(ActualitesPage, on_delete=models.CASCADE, related_name="actu_items")
    date = models.DateField()
    titre = models.CharField(max_length=255, blank=True)
    texte = RichTextField()
    image = models.ForeignKey(
        get_image_model_string(),
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="+"
    )

    panels = [
        FieldPanel("date"),
        FieldPanel("titre"),
        FieldPanel("texte"),
        FieldPanel("image"),
    ]

    class Meta:
        verbose_name = "Article"
        ordering = ["-date"]
