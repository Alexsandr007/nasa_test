import os
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from filer.models import Image as FilerImage
from filer.models import Folder
from slider.models import SliderItem

SEED_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'seed_images')

SLIDES = [
    {'title': 'Слайд 1', 'filename': 'slide1.jpg'},
    {'title': 'Слайд 2', 'filename': 'slide2.jpg'},
    {'title': 'Слайд 3', 'filename': 'slide3.jpg'},
    {'title': 'Слайд 4', 'filename': 'slide4.jpg'},
    {'title': 'Слайд 5', 'filename': 'slide5.jpg'},
]


class Command(BaseCommand):
    help = 'Заполняет слайдер 5 изображениями из папки seed_images/'

    def handle(self, *args, **kwargs):
        if SliderItem.objects.exists():
            self.stdout.write(self.style.WARNING(
                f'Слайдер уже содержит {SliderItem.objects.count()} записей — пропускаем.'
            ))
            return

        seed_dir = os.path.abspath(SEED_DIR)

        if not os.path.isdir(seed_dir):
            self.stdout.write(self.style.ERROR(
                f'Папка seed_images/ не найдена: {seed_dir}\n'
                f'Создайте папку и положите в неё: slide1.jpg ... slide5.jpg'
            ))
            return

        folder, _ = Folder.objects.get_or_create(name='Слайдер')
        added = 0

        for i, slide in enumerate(SLIDES, start=1):
            filepath = os.path.join(seed_dir, slide['filename'])

            if not os.path.isfile(filepath):
                self.stdout.write(self.style.WARNING(
                    f'  — Файл не найден, пропускаем: {slide["filename"]}'
                ))
                continue

            try:
                with open(filepath, 'rb') as f:
                    image_data = f.read()

                filer_image = FilerImage(
                    folder=folder,
                    original_filename=slide['filename'],
                )
                filer_image.file.save(
                    slide['filename'],
                    ContentFile(image_data),
                    save=True,
                )

                SliderItem.objects.create(
                    title=slide['title'],
                    image=filer_image,
                    order=i,
                )

                self.stdout.write(self.style.SUCCESS(f'{slide["title"]} ({slide["filename"]})'))
                added += 1

            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Ошибка {slide["filename"]}: {e}'))

        self.stdout.write(self.style.SUCCESS(f'\nГотово! Добавлено {added} слайдов.'))