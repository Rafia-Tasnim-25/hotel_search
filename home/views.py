from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import render
from .models import GFG


def home(request):
    return render(request, 'home.html')


def get_hotel(request):
    try:
        queryset = GFG.objects.all()

        location = request.GET.get('location', '').strip()
        if location:
            queryset = queryset.filter(location__iexact=location)

        search_by = request.GET.get('search_by', 'name').lower()
        search = request.GET.get('search', '').strip()
        if search:
            if search_by == 'price':
                try:
                    exact_price = int(float(search))
                    queryset = queryset.filter(hotel_price=exact_price)
                except ValueError:
                    queryset = queryset.none()
            else:
                queryset = queryset.filter(
                    Q(hotel_name__icontains=search) | Q(location__icontains=search)
                )

        amount = request.GET.get('amount', '').strip()
        if amount:
            try:
                max_price = int(float(amount))
                queryset = queryset.filter(hotel_price__lte=max_price)
            except ValueError:
                pass

        sort_by = request.GET.get('sort_by', 'asc').lower()
        order_field = '-hotel_price' if sort_by == 'dsc' else 'hotel_price'
        queryset = queryset.order_by(order_field, 'hotel_name')

        data = [
            {
                'id': obj.id,
                'hotel_name': obj.hotel_name,
                'location': obj.location,
                'hotel_price': obj.hotel_price,
                'hotel_description': obj.hotel_description,
            }
            for obj in queryset
        ]
        return JsonResponse(data, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
