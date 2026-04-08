from django.contrib import admin
from .models import (
    Brand, CarModel, City, Seller, Option, Car, CarPhoto,
    NewsTab, FeaturedArticle, LatestNews, FooterServiceLink, SocialNetwork
)

class CarPhotoInline(admin.TabularInline):
    model = CarPhoto
    extra = 1
    fields = ('image', 'is_main', 'position')
    ordering = ('position',)

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('id', 'model', 'year', 'price_usd', 'fuel', 'transmission', 'location', 'posted_time')

    list_filter = ('condition', 'body_type', 'fuel', 'transmission', 'drive', 'is_exchange_possible', 'vin_checked')

    search_fields = ('vin_code', 'license_plate', 'description')

    filter_horizontal = ('options',)

    inlines = [CarPhotoInline]

    readonly_fields = ('posted_time',)


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(CarModel)
class CarModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'brand')
    list_filter = ('brand',)
    search_fields = ('name', 'brand__name')


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'region')
    list_filter = ('region',)
    search_fields = ('name', 'region')


@admin.register(Seller)
class SellerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'seller_type', 'since')
    list_filter = ('seller_type',)
    search_fields = ('name', 'phone')


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(NewsTab)
class NewsTabAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'is_active', 'url')
    list_filter = ('is_active',)


@admin.register(FeaturedArticle)
class FeaturedArticleAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category')
    list_filter = ('category',)
    search_fields = ('title',)


@admin.register(LatestNews)
class LatestNewsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'date')
    search_fields = ('title',)


@admin.register(FooterServiceLink)
class FooterServiceLinkAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'url')


@admin.register(SocialNetwork)
class SocialNetworkAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'link_url')