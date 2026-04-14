from django.http import JsonResponse
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from django.template.loader import render_to_string
from .models import Car, Brand, NewsTab, FeaturedArticle, LatestNews, FooterServiceLink, SocialNetwork

def home(request):
    cars_queryset = Car.objects.select_related(
        'model', 'model__brand', 'location', 'seller'
    ).prefetch_related(
        'photos', 'options'
    ).order_by('-id')

    paginator = Paginator(cars_queryset, 9)
    page_number = request.GET.get('page', 1)
    cars_page = paginator.get_page(page_number)

    if request.GET.get('ajax') == '1':
        html = render_to_string(
            'main/includes/car_items_ajax.html',
            {'cars': cars_page},
            request=request
        )
        return JsonResponse({
            'html': html,
            'has_next': cars_page.has_next()
        })

    brands = Brand.objects.all()
    tabs = NewsTab.objects.all()
    article = FeaturedArticle.objects.all()
    lNews = LatestNews.objects.all()
    footerServiceLinks = FooterServiceLink.objects.all()
    socialNetworks = SocialNetwork.objects.all()

    return render(request, 'main/home.html', {
        'cars': cars_page,
        'marks': brands,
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