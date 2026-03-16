from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .serializers import ProductSerializer
from .models import Product

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # --------------------------------------
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_fields = {
        'category':['exact'],
        'in_stock':['exact'],
        'price':['gte','lte','exact'],
        'name':['icontains']
    }
    # поисковая строка с фильтрацией
    search_fields = ['name','category']
    ordering_fields = ['price','name']
    ordering = ['name']

    # полный список самых полезных фильтраций
    # exact - точное совпадение
    # iexact - точное совпадение без учета регистра
    # contains - содержит подстрочку (с учетом регистра)
    # icontains - содержит подстрочку (без учета регистра)
    # gte - больше или равно
    # gt - строго больше
    # lte - меньше или равно
    # lt - строго меньше
    # ln - в списке значений
    # startwitch/ icestartwicth - начинается с какой-то буквы (с учетом регистра / без учета регистра)
    # endwitch / iendwitch - заканчивается на (с учетмо регистра/без учета регистра)
    # range - в определенном диапозоне (от и до)
    # isnull - проверка на NULL (объект с указанным описанием не нулевым)
    # date,year,mount,day - для дат (объекты добавленные в определенное время)