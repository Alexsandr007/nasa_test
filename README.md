# NASA Landing Page

Лендинг NASA на Django 5.2 с Bootstrap 5 и слайдером фотографий.
Фотографии для слайдера управляются через Django Admin.

---

## Технологии

- **Python 3.12** / **Django 5.2**
- **MySQL 8.0**
- **Bootstrap 5**
- **Slick Slider** — слайдер с синхронизацией миниатюр
- **django-filer** — управление изображениями
- **django-admin-sortable2** — drag & drop сортировка в админке
- **Docker** / **Docker Compose**

---

## Быстрый старт

### 1. Клонировать репозиторий

```bash
git clone https://github.com/Alexsandr007/nasa_test.git
cd nasa_test
```


### 2. Запустить через Docker

```bash
docker-compose up --build
```

При первом запуске автоматически выполнится:
- Применение миграций
- Создание суперпользователя `admin / admin`
- Загрузка 5 слайдов из папки `seed_images/`

---

## Доступ

| URL | Описание |
|-----|----------|
| http://localhost:8000 | Главная страница |
| http://localhost:8000/admin | Панель администратора |

Логин: `admin`
Пароль: `admin`

---

## Управление слайдером

1. Открыть http://localhost:8000/admin
2. Перейти в раздел **Слайдер → Элементы слайдера**
3. Добавить запись — загрузить фото через **django-filer**, указать название
4. Менять порядок слайдов перетаскиванием (drag & drop)

---

## Структура проекта

```
nasa_test/
├── nasa_test/                  # Настройки Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── slider/                     # Приложение слайдера
│   ├── management/
│   │   └── commands/
│   │       ├── create_superuser.py
│   │       └── seed_slides.py
│   ├── migrations/
│   ├── static/
│   │   └── slider/
│   │       └── icons/          # SVG иконки секции преимуществ
│   ├── templates/
│   │   └── slider/
│   │       └── index.html
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── seed_images/                # Начальные фото для слайдера
├── Dockerfile
├── docker-compose.yml
├── wait_for_db.py
└── req.pip
```

---

## Зависимости

Все зависимости перечислены в `req.pip`:

```
Django==5.2
mysqlclient==2.2.4
django-filer==3.3.1
django-admin-sortable2==2.2.3
Pillow==10.3.0
django-mptt==0.16.0
easy-thumbnails==2.10
django-admin-autocomplete-filter==0.7.1
```

---

## Остановка контейнеров

```bash
docker-compose down
```

Для полного сброса включая базу данных:

```bash
docker-compose down -v
```
