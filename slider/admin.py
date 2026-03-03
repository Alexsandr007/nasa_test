from django.contrib import admin
from django.utils.html import format_html
from adminsortable2.admin import SortableAdminMixin
from .models import SliderItem


@admin.register(SliderItem)
class SliderItemAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ('order', 'image_preview', 'title')
    list_display_links = ('title',)
    search_fields = ('title',)
    fields = ('title', 'image', 'order')

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="height:60px; border-radius:4px;" />',
                obj.image.url
            )
        return '—'

    image_preview.short_description = 'Фото'


admin.site.site_header = 'Управление сайтом'
admin.site.site_title = 'Админ-панель'
admin.site.index_title = 'Добро пожаловать в панель управления'