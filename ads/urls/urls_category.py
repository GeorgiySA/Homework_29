from django.urls import path

from ads.views import category_views


urlpatterns = [
    path('', category_views.CategoryListView.as_view()),
    path('<int:pk>/', category_views.CategoryDetailView.as_view()),
    path('create/', category_views.CategoryCreateView.as_view()),
    path('<int:pk>/update/', category_views.CategoryUpdateView.as_view()),
    path('<int:pk>/image/', category_views.CategoryUploadImageView.as_view()),
    path('<int:pk>/delete/', category_views.CategoryDeleteView.as_view()),
]