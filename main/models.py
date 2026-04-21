from django.db import models

class Brand(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    logo_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.name}"
    
class CarModel(models.Model):
    name = models.CharField(max_length=100)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='models')

    def __str__(self):
        return f"{self.brand.name} {self.name}"
class City(models.Model):
    name = models.CharField(max_length=100)
    region = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}, {self.region}"
class Seller(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    seller_type = models.CharField(max_length=100)
    since = models.PositiveIntegerField()

    def __str__(self):
        return self.name
class Option(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Car(models.Model):
    FUEL_CHOICES = [
        ("petrol", "Бензин"),
        ("diesel", "Дизель"),
        ("gas", "Газ"),
        ("hybrid", "Гібрид"),
        ("electric", "Електро"),
    ]

    TRANSMISSION_CHOICES = [
        ("manual", "Механічна"),
        ("automatic", "Автомат"),
        ("cvt", "Варіатор"),
        ("robot", "Робот"),
    ]

    BODY_TYPE_CHOICES = [
        ("sedan", "Седан"),
        ("wagon", "Універсал"),
        ("hatchback", "Хетчбек"),
        ("suv", "Позашляховик"),
        ("coupe", "Купе"),
        ("convertible", "Кабріолет"),
        ("pickup", "Пікап"),
        ("van", "Мінівен"),
    ]

    CONDITION_CHOICES = [
        ("new", "Нове"),
        ("used", "Вживане"),
        ("damaged", "Після ДТП"),
        ("repair", "Під ремонт"),
    ]

    DRIVE_CHOICES = [
        ("fwd", "Передній"),
        ("rwd", "Задній"),
        ("awd", "Повний"),
    ]

    id = models.AutoField(primary_key=True)

    price_usd = models.IntegerField(default=0)
    price_uah = models.IntegerField(default=0)
    power_reserve = models.IntegerField(default=0)

    engine = models.CharField(max_length=100, default="Не вказано")

    location = models.ForeignKey(City, on_delete=models.CASCADE, null=True)
    posted_time = models.CharField(max_length=100, default="Щойно")

    vin_checked = models.BooleanField(default=False)
    model = models.ForeignKey(CarModel, on_delete=models.CASCADE, null=True)
    generation = models.CharField(max_length=100, default="Не вказано")
    year = models.PositiveIntegerField(default=2000)
    mileage = models.PositiveIntegerField(default=0)

    fuel = models.CharField(max_length=20, choices=FUEL_CHOICES, default="petrol")
    engine_code = models.CharField(max_length=50, blank=True, null=True)
    horsepower = models.PositiveIntegerField(default=0)
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES, default="manual")
    drive = models.CharField(max_length=20, choices=DRIVE_CHOICES, default="fwd")
    body_type = models.CharField(max_length=20, choices=BODY_TYPE_CHOICES, default="sedan")

    doors = models.PositiveIntegerField(default=4)
    seats = models.PositiveIntegerField(default=5)
    color = models.CharField(max_length=50, default="Не вказано")
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE, null=True)

    is_exchange_possible = models.BooleanField(default=False)
    is_credit_available = models.BooleanField(default=False)
    vin_code = models.CharField(max_length=50, blank=True, null=True)
    license_plate = models.CharField(max_length=20, blank=True, null=True)

    description = models.TextField(default="")
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default="used")

    owners_count = models.PositiveIntegerField(default=1)
    accident_free = models.BooleanField(default=True)
    customs_cleared = models.BooleanField(default=True)
    service_book = models.BooleanField(default=False)
    last_service = models.CharField(max_length=50, blank=True, null=True)

    options = models.ManyToManyField(Option, blank=True, related_name='cars')

    def __str__(self):
        return f"{self.model.brand.name} {self.model.name} {self.year} ({self.price_usd}$)"

    def mileage_thousands(self):
        return self.mileage // 1000

    @property
    def main_photo_url(self):

        all_photos = list(self.photos.all())

        if not all_photos:
            return "https://via.placeholder.com/400x300?text=No+Photo"

        main_photo = next((photo for photo in all_photos if photo.is_main), None)

        if not main_photo:
            main_photo = all_photos[0]

        if main_photo and main_photo.image:
            return main_photo.image.url

        return "https://via.placeholder.com/400x300?text=No+Photo"
class CarPhoto(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='cars/photos/%Y/%m/%d/')
    is_main = models.BooleanField(default=False)
    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['position']

    def __str__(self):
        return f"Фото для {self.car.model.name}"

class NewsTab(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    url = models.URLField()
    is_active = models.BooleanField()

    def __str__(self):
        return f"{self.title}"
class FeaturedArticle(models.Model):
    id = models.AutoField(primary_key=True)
    category = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    image_url = models.URLField()
    url = models.URLField()

    def __str__(self):
        return f"{self.title}"
class LatestNews(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    date = models.CharField(max_length=100)
    image_url = models.URLField()
    url = models.URLField()

    def __str__(self):
        return f"{self.title}"
class FooterServiceLink(models.Model):
    name = models.CharField(max_length=100)
    url = models.URLField()
    icon = models.URLField()

    def __str__(self):
        return f"{self.name}"
class SocialNetwork(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    logo_url = models.URLField()
    link_url = models.URLField()

    def __str__(self):
        return f"{self.name}"

class Role(models.Model):
    USER = 'user'
    SELLER = 'seller'
    DEALER = 'dealer'
    MODERATOR = 'moderator'
    ADMIN = 'admin'

    ROLE_CHOICES = [
        (USER, 'Користувач'),
        (MODERATOR, 'Модератор'),
        (ADMIN, 'Адміністратор'),
    ]

    name = models.CharField(max_length=20, choices=ROLE_CHOICES, unique=True)
    description = models.CharField(max_length=255, blank=True, null=True, help_text="Опис прав цієї ролі")

class User(models.Model):
    id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    pass_hash = models.CharField(max_length=128)
    refresh_token = models.CharField(max_length=255)

    balance = models.IntegerField(default=0)
    count_favorite_car = models.IntegerField(default=0)

    def str(self):
        return f"{self.first_name} {self.last_name}"