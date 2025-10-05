from decimal import Decimal, InvalidOperation
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, get_object_or_404

from .models import Product


def _base_queryset_by_category(category_id: int):
    """
    Hỗ trợ cả 2 schema:
    - Cũ:  Product.CategoryId (ForeignKey)
    - Mới: Product.category   (ForeignKey)
    """
    # Ưu tiên field mới nếu có
    if any(f.name == 'category' for f in Product._meta.get_fields()):
        return Product.objects.filter(category_id=category_id)
    # fallback theo schema cũ
    return Product.objects.filter(CategoryId_id=category_id)


def list_by_category(request, category_id):
    # Base queryset theo category
    qs = _base_queryset_by_category(category_id).select_related()

    # ------ Lọc theo query string (giống sidebar MultiShop) ------
    q = (request.GET.get('q') or '').strip()
    min_price = (request.GET.get('min') or '').strip()
    max_price = (request.GET.get('max') or '').strip()

    if q:
        qs = qs.filter(Q(Title__icontains=q) | Q(Description__icontains=q))

    # Ép kiểu an toàn cho giá
    def to_decimal(val):
        if not val:
            return None
        try:
            return Decimal(val)
        except (InvalidOperation, ValueError):
            return None

    min_dec = to_decimal(min_price)
    max_dec = to_decimal(max_price)

    if min_dec is not None:
        qs = qs.filter(Price__gte=min_dec)
    if max_dec is not None:
        qs = qs.filter(Price__lte=max_dec)

    # Sắp xếp mới nhất trước (tùy chỉnh theo nhu cầu)
    qs = qs.order_by('-id')

    # ------ Phân trang ------
    paginator = Paginator(qs, 12)  # 12 sản phẩm / trang
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'products': page_obj.object_list,
        'page_obj': page_obj,
        'category_id': category_id,
        'q': q,
        'min': min_price,
        'max': max_price,
    }
    return render(request, 'Product/listProduct.html', context)


def detail(request, product_id):
    product = get_object_or_404(Product.objects.select_related(), pk=product_id)
    return render(request, 'Product/DetailProduct.html', {'product': product})
