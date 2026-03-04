from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField, StreamField
from wagtail import blocks
from wagtail.admin.panels import FieldPanel
from wagtail.images.blocks import ImageChooserBlock

class SectionBlock(blocks.StructBlock):
    image = ImageChooserBlock(required=True, help_text="Image d'illustration")
    title = blocks.CharBlock(required=True, max_length=255, help_text="Titre de la section")
    paragraph = blocks.RichTextBlock(required=True, help_text="Texte descriptif")

    class Meta:
        template = "home/blocks/section_block.html"
        icon = "image"
        label = "Bloc Section"

class HomePage(Page):
    main_title = models.TextField(default="WHO PLAY WITH MOONLIGHT")
    subtitle = models.CharField(max_length=255, default="Huskies sibériens - Élevage familial")
    
    content_blocks = StreamField([
        ('section_block', SectionBlock()),
    ], use_json_field=True, blank=True)

    content_panels = Page.content_panels + [
        FieldPanel('main_title'),
        FieldPanel('subtitle'),
        FieldPanel('content_blocks'),
    ]
