import json

from django.core.paginator import Paginator
from django.db.models import Count
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, DetailView, CreateView, UpdateView, \
    DeleteView

from Homework_28_2 import settings
from users.models import User, Location


class UserListView(ListView):
    model = User

    def get_queryset(self):
        return User.objects.order_by('username')

    def get(self, request, *args, **kwargs):
        queryset = self.get_queryset()

        queryset = queryset.annotate(total_ads=Count('ads'))

        paginator = Paginator(queryset, settings.TOTAL_ON_PAGE)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        users = [
            {
                "id": user.id,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "username": user.username,
                "role": user.role,
                "age": user.age,
                "total_ads": user.total_ads,
                "locations": [location.name for location in user.location.all()],
            }
            for user in page_obj
        ]

        response = {
            "items": users,
            "num_pages": page_obj.paginator.num_pages,
            "total": page_obj.paginator.count,
        }

        return JsonResponse(response, safe=False)


@method_decorator(csrf_exempt, name='dispatch')
class UserDetailView(DetailView):
    model = User

    def get(self, request, *args, **kwargs):
        try:
            user = self.get_object()
        except:
            return JsonResponse({"error": "not found"}, status=404)

        return JsonResponse({
            "id": user.id,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "username": user.username,
            "role": user.role,
            "age": user.age,
            "locations": [location.name for location in user.location.all()],
        })


@method_decorator(csrf_exempt, name='dispatch')
class UserCreateView(CreateView):
    model = User
    fields = ['first_name', 'last_name', 'username', 'role', 'age', 'locations' ]

    def post(self, request, *args, **kwargs):
        user_data = json.loads(request.body)

        user = User.objects.create(
            first_name=user_data['first_name'],
            last_name=user_data['last_name'],
            username=user_data['username'],
            role=user_data['role'],
            age=user_data['age'],
        )

        for location_data in user_data['locations']:
            location, created = Location.objects.get_or_create(
                name=location_data
            )
            user.location.add(location)

        return JsonResponse({
            "id": user.id,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "username": user.username,
            "role": user.role,
            "age": user.age,
            "locations": [location.name for location in user.location.all()],
        })


@method_decorator(csrf_exempt, name='dispatch')
class UserUpdateView(UpdateView):
    model = User
    fields = ['first_name', 'last_name', 'username', 'role', 'age']

    def patch(self, request, *args, **kwargs):
        self.object = self.get_object()
        data = json.loads(request.body)

        for field in ('first_name', 'last_name', 'username', 'role', 'age'):
            if data.get(field) is not None:
                setattr(self.object, field, data[field])

        self.object.save()

        if 'locations' in data and data['locations'] is not None:
            locations = []
            for name in data['locations']:
                loc, _ = Location.objects.get_or_create(name=name)
                locations.append(loc)
            self.object.location.set(locations)

        return JsonResponse({
            "id": self.object.id,
            "first_name": self.object.first_name,
            "last_name": self.object.last_name,
            "username": self.object.username,
            "role": self.object.role,
            "age": self.object.age,
            "locations": [loc.name for loc in self.object.location.all()],
        })


@method_decorator(csrf_exempt, name='dispatch')
class UserDeleteView(DeleteView):
    model = User
    success_url = '/'

    def delete(self, request, *args, **kwargs):
        super().delete(request, *args, **kwargs)

        return JsonResponse({"status": "ok"}, status=200)
