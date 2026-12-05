from rest_framework.generics import CreateAPIView, \
    UpdateAPIView, DestroyAPIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.viewsets import ModelViewSet

from ads.models import Ads, Category
from ads.serializers.views_serializers import AdsListSerializer, \
    AdsDetailSerializer, AdsCreateSerializers, AdsUpdateSerializer, \
    AdsSerializer, AdsDestroySerializer


class AdsViewSet(ModelViewSet):

    def get_serializer_class(self):
        if self.action == 'list':
            return AdsListSerializer
        return AdsDetailSerializer

    def get_queryset(self):
        qs = Ads.objects.all()

        # Поиск по номеру категории
        category = self.request.GET.get('category', '').strip().rstrip('/')
        if category.isdigit():
            qs = qs.filter(category_id=int(category))

        # Поиск по тексту в поле name модели ads
        text = self.request.GET.get('text', '').strip().strip('"').strip("'")
        if text:
            qs = qs.filter(name__icontains=text)

        # Поиск по названию локации
        location = self.request.GET.get('location', '').strip().strip('"').strip("'")
        if location:
            qs = qs.filter(
                author__location__name__icontains=location
            ).distinct()

        # Фильтрация по диапазону цены
        price_from = self.request.GET.get('price_from', '').strip()
        price_to = self.request.GET.get('price_to', '').strip().rstrip('/')

        if price_from.isdigit():
            qs = qs.filter(price__gte=int(price_from))
        if price_to.isdigit():
            qs = qs.filter(price__lte=int(price_to))

        return qs


class AdsCreateView(CreateAPIView):
    queryset = Ads.objects.all()
    serializer_class = AdsCreateSerializers


class AdsUpdateView(UpdateAPIView):
    queryset = Ads.objects.all()
    serializer_class = AdsUpdateSerializer


class AdsUploadImageView(UpdateAPIView):
    queryset = Ads.objects.all()
    serializer_class = AdsSerializer
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)


class AdsDeleteView(DestroyAPIView):
    queryset = Ads.objects.all()
    serializer_class = AdsDestroySerializer
