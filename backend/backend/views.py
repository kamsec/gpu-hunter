from django.views.generic import TemplateView
from django.shortcuts import get_object_or_404
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Product, Price, DailyLowestPrice
from .serializers import ProductSerializer, PriceSerializer, DailyLowestPriceSerializer
from django_filters.rest_framework import DjangoFilterBackend
from datetime import datetime, timedelta
from django_filters import FilterSet
from django.utils.timezone import timedelta
from django.db.models import QuerySet

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    http_method_names = ['get', 'options']  #  ['get', 'post', 'head', 'put', 'delete']
    # permission_classes = (HasGroupPermission,)
    # required_groups = REQ_GROUPS_BOOKINGS

    def list(self):
        queryset = Product.objects.all()
        serializer = ProductSerializer(queryset, many=True)
        return Response(serializer.data)

    # def create(self, request, *args, **kwargs):  # POST
    #     many = True if isinstance(request.data, list) else False
    #     serializer = self.get_serializer(data=request.data, many=many, context={'request': request})
    #     print(request.data)
    #     # serializer = ProductSerializer(data=request.data, many=True, context={'request': request})
    #     if serializer.is_valid():
    #         serializer.save()
    #         # return super().create(request, *args, **kwargs)
    #         return Response(serializer.data, status=status.HTTP_201_CREATED)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # def update(self, request, *args, **kwargs):  # PUT
    #     instance = self.get_object()
    #     serializer = ProductSerializer(instance=instance, data=request.data, context={'request': request})
    #     if serializer.is_valid():
    #         return super().update(request, *args, **kwargs)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PriceFilter(FilterSet):
    # min_price = filters.NumberFilter(field_name="price", lookup_expr='gte')
    # max_price = filters.NumberFilter(field_name="price", lookup_expr='lte')
    class Meta:
        model = Price
        # fields = ['product', 'brand', 'shop']
        fields = {
            'product': ["in"],
            'brand': ["in"],
            'shop': ["in"]
        }

class PricesViewSet(viewsets.ModelViewSet):
    queryset = Price.objects.all()
    serializer_class = PriceSerializer
    http_method_names = ['get', 'options']
    filter_backends = [DjangoFilterBackend]
    filterset_class = PriceFilter

    # https://stackoverflow.com/questions/4008834/query-all-rows-and-return-most-recent-of-each-duplicate
    def list(self, request):
        if (request.GET.get('product__in') in [None, ''] or
            request.GET.get('brand__in') in [None, ''] or
            request.GET.get('shop__in') in [None, '']):
            return Response(PriceSerializer(Price.objects.none(), many=True).data)
        try:  # TODO make such try excepts in other viewset too
            latest_timestamp = Price.objects.latest('timestamp').timestamp
        except Price.DoesNotExist:
            return Response(PriceSerializer(Price.objects.none(), many=True).data)
        queryset: QuerySet = Price.objects.filter(timestamp__date=latest_timestamp)  #  full day, not only latest
        queryset = self.filter_queryset(queryset)

        # this limit to latest timestamps (but if its not available then e.g. 2nd latest, from that day)
        # https://stackoverflow.com/questions/4008834/query-all-rows-and-return-most-recent-of-each-duplicate
        queryset = queryset.order_by("-timestamp")
        seen = set()
        keep = []
        for o in queryset:
            if o.url not in seen:  # it makes sense to use url here as it combines name-brand-shop-full_name !
                keep.append(o.id)
                seen.add(o.url)

        # convert list to queryset so can use .order_by and .distinct if needed
        queryset = Price.objects.filter(id__in=keep)

        if request.GET.get('distinct') == 'true':
            queryset = queryset.order_by('product', 'price')
            queryset = queryset.distinct('product')

        serializer = PriceSerializer(queryset, many=True)
        return Response(serializer.data)


class DailyLowestPriceViewSet(viewsets.ModelViewSet):
    queryset = DailyLowestPrice.objects.all()
    serializer_class = DailyLowestPriceSerializer
    http_method_names = ['get', 'options']

    def list(self, request):
        if (request.GET.get('date_range') in [None, ''] or
            request.GET.get('date_range') not in ['week', 'month', 'year']
            ):  # todo check if ?date_range=week&date_range=month wont crash it
            return Response(DailyLowestPriceSerializer(DailyLowestPrice.objects.none(), many=True).data)
        try:
            DailyLowestPrice.objects.latest('timestamp').timestamp
        except DailyLowestPrice.DoesNotExist:
            return Response(DailyLowestPriceSerializer(DailyLowestPrice.objects.none(), many=True).data)
        end_time = datetime.utcnow() + timedelta(days=1)

        # todo fix frontend behaviour for response []
        if request.GET.get('date_range') == 'week': days = 7
        if request.GET.get('date_range') == 'month': days = 31
        if request.GET.get('date_range') == 'year': days = 356
        start_time = end_time - timedelta(days=days)

        queryset = DailyLowestPrice.objects.all()
        daily_lowest_prices = (queryset
            .filter(timestamp__gte=start_time, timestamp__lte=end_time)
            .values('product', 'price', 'timestamp')
            .order_by('timestamp', 'product')
            )
        date_list = reversed([end_time - timedelta(days=x+1) for x in range(days)])
        date_list = [x.strftime('%d/%m') for x in date_list]
        data = [{'timestamp': x} for x in date_list]
        for record in daily_lowest_prices:
            record_timestamp = record['timestamp'].strftime('%d/%m')
            for i, x in enumerate(data):
                if x['timestamp'] == record_timestamp:
                    data[i][record['product']] = record['price']
        return Response(data)

