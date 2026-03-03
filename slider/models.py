from django.db import models
from filer.fields.image import FilerImageField


class SliderItem(models.Model):
    title = models.CharField('Название', max_length=255)
    image = FilerImageField(
        verbose_name='Фотография',
        on_delete=models.CASCADE,
        related_name='slider_items',
    )
    order = models.PositiveIntegerField('Порядок', default=0, db_index=True)

    class Meta:
        verbose_name = 'Слайд'
        verbose_name_plural = 'Слайды'
        ordering = ['order']

    def __str__(self):
        return self.title