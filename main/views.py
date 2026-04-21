from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.template.loader import render_to_string
from .models import Car, Brand, City, NewsTab, FeaturedArticle, LatestNews, FooterServiceLink, SocialNetwork


def home(request):
    cars = Car.objects.select_related(
        'model',
        'model__brand',
        'location',
        'seller'
    ).prefetch_related(
        'photos',
        'options'
    ).all()

    condition = request.GET.get('condition', 'all')
    transport_type = request.GET.get('transport_type')
    brand_id = request.GET.get('brand')
    year_from = request.GET.get('year_from')
    year_to = request.GET.get('year_to')
    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')
    region = request.GET.get('region')
    fuel = request.GET.get('fuel')
    transmission = request.GET.get('transmission')

    if condition == 'used':
        cars = cars.filter(condition='used')
    elif condition == 'new':
        cars = cars.filter(condition='new')

    if transport_type:
        cars = cars.filter(body_type=transport_type)
    if brand_id:
        cars = cars.filter(model__brand_id=brand_id)
    if year_from:
        cars = cars.filter(year__gte=year_from)
    if year_to:
        cars = cars.filter(year__lte=year_to)
    if price_from:
        cars = cars.filter(price_usd__gte=price_from)
    if price_to:
        cars = cars.filter(price_usd__lte=price_to)
    if region:
        cars = cars.filter(location__region=region)
    if fuel:
        cars = cars.filter(fuel=fuel)
    if transmission:
        cars = cars.filter(transmission=transmission)

    brands = Brand.objects.all().order_by('name')
    regions = City.objects.values_list('region', flat=True).distinct().order_by('region')

    tabs = NewsTab.objects.all()
    article = FeaturedArticle.objects.all()
    lNews = LatestNews.objects.all()
    footerServiceLinks = FooterServiceLink.objects.all()
    socialNetworks = SocialNetwork.objects.all()

    return render(request, 'main/home.html', {
        'cars': cars,
        'brands': brands,
        'marks': brands,
        'regions': regions,
        'body_types': Car.BODY_TYPE_CHOICES,
        'fuels': Car.FUEL_CHOICES,
        'transmissions': Car.TRANSMISSION_CHOICES,

        'news': tabs,
        'article': article,
        'latest_news': lNews,
        'social_networks': socialNetworks,
        'service_links': footerServiceLinks,
    })


def about(request):
    footerServiceLinks = FooterServiceLink.objects.all()
    return render(request, 'main/about.html', {'service_links': footerServiceLinks})


def likes(request):
    footerServiceLinks = FooterServiceLink.objects.all()
    return render(request, 'main/likes.html', {'service_links': footerServiceLinks})


def get_liked_cars_api(request):
    ids = request.GET.getlist('ids[]')

    if not ids:
        return JsonResponse({'html': ''})

    cars = Car.objects.select_related(
        'model',
        'model__brand',
        'location'
    ).prefetch_related(
        'photos'
    ).filter(id__in=ids)

    html = render_to_string('main/includes/rendered_cars.html', {'cars': cars})

    return JsonResponse({'html': html})


def car(request, car_id):
    footerServiceLinks = FooterServiceLink.objects.all()

    car_item = get_object_or_404(
        Car.objects.select_related('model', 'model__brand', 'location', 'seller').prefetch_related('photos', 'options'),
        id=car_id
    )

    return render(request, 'main/car.html', {'car': car_item, 'service_links': footerServiceLinks})

def used_cars(request):
    cars = Car.objects.select_related(
        'model', 'model__brand', 'location', 'seller'
    ).prefetch_related('photos', 'options').filter(condition='used')

    transport_type = request.GET.get('transport_type')
    brand_id = request.GET.get('brand')
    year_from = request.GET.get('year_from')
    year_to = request.GET.get('year_to')
    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')
    region = request.GET.get('region')
    fuel = request.GET.get('fuel')
    transmission = request.GET.get('transmission')

    if transport_type: cars = cars.filter(body_type=transport_type)
    if brand_id: cars = cars.filter(model__brand_id=brand_id)
    if year_from: cars = cars.filter(year__gte=year_from)
    if year_to: cars = cars.filter(year__lte=year_to)
    if price_from: cars = cars.filter(price_usd__gte=price_from)
    if price_to: cars = cars.filter(price_usd__lte=price_to)
    if region: cars = cars.filter(location__region=region)
    if fuel: cars = cars.filter(fuel=fuel)
    if transmission: cars = cars.filter(transmission=transmission)

    brands = Brand.objects.all().order_by('name')
    regions = City.objects.values_list('region', flat=True).distinct().order_by('region')

    return render(request, 'main/used_cars.html', {
        'cars': cars,
        'brands': brands,
        'regions': regions,
        'body_types': Car.BODY_TYPE_CHOICES,
        'fuels': Car.FUEL_CHOICES,
        'transmissions': Car.TRANSMISSION_CHOICES,
    })


def new_cars(request):
    cars = Car.objects.select_related(
        'model', 'model__brand', 'location', 'seller'
    ).prefetch_related('photos', 'options').filter(condition='new')

    transport_type = request.GET.get('transport_type')
    brand_id = request.GET.get('brand')
    year_from = request.GET.get('year_from')
    year_to = request.GET.get('year_to')
    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')
    region = request.GET.get('region')
    fuel = request.GET.get('fuel')
    transmission = request.GET.get('transmission')

    if transport_type: cars = cars.filter(body_type=transport_type)
    if brand_id: cars = cars.filter(model__brand_id=brand_id)
    if year_from: cars = cars.filter(year__gte=year_from)
    if year_to: cars = cars.filter(year__lte=year_to)
    if price_from: cars = cars.filter(price_usd__gte=price_from)
    if price_to: cars = cars.filter(price_usd__lte=price_to)
    if region: cars = cars.filter(location__region=region)
    if fuel: cars = cars.filter(fuel=fuel)
    if transmission: cars = cars.filter(transmission=transmission)

    brands = Brand.objects.all().order_by('name')
    regions = City.objects.values_list('region', flat=True).distinct().order_by('region')

    return render(request, 'main/new_cars.html', {
        'cars': cars,
        'brands': brands,
        'regions': regions,
        'body_types': Car.BODY_TYPE_CHOICES,
        'fuels': Car.FUEL_CHOICES,
        'transmissions': Car.TRANSMISSION_CHOICES,
    })

def search(request):
    cars = Car.objects.select_related(
        'model', 'model__brand', 'location', 'seller'
    ).prefetch_related('photos', 'options').all()

    condition = request.GET.get('condition')
    transport_type = request.GET.get('transport_type')
    brand_id = request.GET.get('brand')
    year_from = request.GET.get('year_from')
    year_to = request.GET.get('year_to')
    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')
    region = request.GET.get('region')
    fuel = request.GET.get('fuel')
    transmission = request.GET.get('transmission')

    if condition and condition != 'all':
        cars = cars.filter(condition=condition)
    if transport_type:
        cars = cars.filter(body_type=transport_type)
    if brand_id:
        cars = cars.filter(model__brand_id=brand_id)
    if year_from:
        cars = cars.filter(year__gte=year_from)
    if year_to:
        cars = cars.filter(year__lte=year_to)
    if price_from:
        cars = cars.filter(price_usd__gte=price_from)
    if price_to:
        cars = cars.filter(price_usd__lte=price_to)
    if region:
        cars = cars.filter(location__region=region)
    if fuel:
        cars = cars.filter(fuel=fuel)
    if transmission:
        cars = cars.filter(transmission=transmission)

    brands = Brand.objects.all().order_by('name')
    regions = City.objects.values_list('region', flat=True).distinct().order_by('region')

    return render(request, 'main/search.html', {
        'cars': cars,
        'brands': brands,
        'regions': regions,
        'body_types': Car.BODY_TYPE_CHOICES,
        'fuels': Car.FUEL_CHOICES,
        'transmissions': Car.TRANSMISSION_CHOICES,
    })

def login (request):
    return render(request, 'main/login.html' )

def logout(request):
    return render(request, 'main/logout.html')

def register(request):
    return render(request, 'main/register.html')