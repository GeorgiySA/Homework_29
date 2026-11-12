import json

from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import DetailView, ListView, CreateView, UpdateView, \
    DeleteView

from Homework_28_2 import settings
from ads.models import Ads, Category
from users.models import User


class AdsListView(ListView):
    model = Ads

    def get_queryset(self):
        return Ads.objects.order_by('-price')

    def get(self, request, *args, **kwargs):
        super().get(request, *args, **kwargs)

        search_text = request.GET.get('text')
        if search_text:
            self.object_list = self.object_list.filter(text=search_text)

        paginator = Paginator(self.object_list, settings.TOTAL_ON_PAGE)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        all_ads = []
        for ad in page_obj:
            all_ads.append({
                "id": ad.id,
                "name": ad.name,
                "author_id": ad.author_id,
                "author": ad.author.username if ad.author_id and User.objects.filter(
                    pk=ad.author_id).exists() else None,
                "price": ad.price,
                "description": ad.description,
                "is_published": ad.is_published,
                "image": str(ad.image) if ad.image else None,
                "category": ad.category.name,
                "category_id": ad.category_id,
            })

        response = {
            "items": all_ads,
            "num_pages": page_obj.paginator.num_pages,
            "total": page_obj.paginator.count,
        }

        return JsonResponse(response, safe=False)

class AdsDetailView(DetailView):
    model = Ads

    def get(self, request, *args, **kwargs):
        try:
            ad = self.get_object()
        except:
            return JsonResponse({"error": "not found"}, status=404)

        return JsonResponse({
            "id": ad.id,
            "name": ad.name,
            "author_id": ad.author_id,
            "author": ad.author.first_name,
            "price": ad.price,
            "description": ad.description,
            "is_published": ad.is_published,
            "image": str(ad.image) if ad.image else None,
            "category_id": ad.category_id,
            "category": ad.category.name,
        })


@method_decorator(csrf_exempt, name='dispatch')
class AdsCreateView(CreateView):
    model = Ads
    fields = ['name', 'author', 'price', 'description', 'is_published', 'category']

    def post(self, request, *args, **kwargs):
        ad_data = json.loads(request.body)
        print("ПОЛУЧЕНО:", ad_data)  # ← временно

        ad_data['author'] = get_object_or_404(User, pk=ad_data['author'])
        ad_data['category'] = get_object_or_404(Category, pk=ad_data['category'])
        ad = Ads.objects.create(**ad_data)

        return JsonResponse({
            "id": ad.id,
            "name": ad.name,
            "author": ad.author.first_name,
            "author_id": ad.author_id,
            "price": ad.price,
            "description": ad.description,
            "is_published": ad.is_published,
            "image": str(ad.image) if ad.image else None,
            "category": ad.category.name,
            "category_id": ad.category_id,
        })


@method_decorator(csrf_exempt, name='dispatch')
class AdsUpdateView(UpdateView):
    model = Ads
    queryset = Ads.objects.all()
    fields = ['name', 'author', 'price', 'description', 'category', 'is_published']

    def get_object(self, queryset=None):
        return get_object_or_404(Ads, pk=self.kwargs['pk'])

    def patch(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        self.object = self.get_object()  # Получаем объект

        if "name" in data:
            self.object.name = data['name']
        if "author_id" in data:
            self.object.author_id = data['author_id']
        if "price" in data:
            self.object.price = data['price']
        if "description" in data:
            self.object.description = data['description']
        if "category_id" in data:
            self.object.category_id = data['category_id']
        if "is_published" in data:
            self.object.is_published = data['is_published']

        self.object.save()

        # Безопасное получение имени автора
        author_name = None
        try:
            if self.object.author_id:
                author_name = self.object.author.username
        except Exception:
            author_name = None

        return JsonResponse({
            "id": self.object.id,
            "name": self.object.name,
            "author_id": self.object.author_id,
            "author": author_name,
            "price": self.object.price,
            "description": self.object.description,
            "is_published": self.object.is_published,
            "category_id": self.object.category_id,
            "image": self.object.image.url if self.object.image else None,
        })


@method_decorator(csrf_exempt, name='dispatch')
class AdsUploadImageView(UpdateView):
    model = Ads
    fields = ['name', 'image']

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        image = request.FILES.get("image")

        self.object.image = image
        self.object.save()
        self.object.refresh_from_db()

        return JsonResponse({
            "id": self.object.id,
            "name": self.object.name,
            "image": self.object.image.url if self.object.image else None,
        })


@method_decorator(csrf_exempt, name='dispatch')
class AdsDeleteView(DeleteView):
    model = Ads
    success_url = "/"

    def delete(self, request, *args, **kwargs):
        super().delete(request, *args, **kwargs)

        return JsonResponse({"status": "ok"}, status=200)
