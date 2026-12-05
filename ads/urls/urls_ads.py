from django.urls import path, include
from rest_framework.routers import DefaultRouter

from ads.views import views_ads
from ads.views.views_ads import AdsViewSet


router = DefaultRouter()
router.register(r'', AdsViewSet, basename='ads')


urlpatterns = [
    path('create/', views_ads.AdsCreateView.as_view()),
    path('<int:pk>/update/', views_ads.AdsUpdateView.as_view()),
    path('<int:pk>/delete/', views_ads.AdsDeleteView.as_view()),
    path('<int:pk>/image/', views_ads.AdsUploadImageView.as_view()),
    path('', include(router.urls)),
]