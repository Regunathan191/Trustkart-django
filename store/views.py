from django.shortcuts import render, get_object_or_404
from .models import product
from category.models import Category


def store(request, category_slug=None):
    category = None

    if category_slug is not None:
        category = get_object_or_404(Category, slug=category_slug)
        products = product.objects.filter(category=category, is_available=True)
    else:
        products = product.objects.filter(is_available=True)

    product_count = products.count()

    context = {
        'products': products,
        'product_count': product_count,
    }
    return render(request, "store/store.html", context)

def product_detail(request, category_slug, product_slug):
    single_product = get_object_or_404(
        product,
        category__slug=category_slug,
        slug=product_slug,
        is_available=True,
    )

    context = {
        'single_product': single_product,
    }
    return render(request, "store/product_detail.html", context)




