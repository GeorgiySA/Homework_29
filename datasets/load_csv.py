import csv
from users.models import User, Location
from ads.models import Category, Ads

# 1. Location — уже загружены, можно пропустить или оставить (update_or_create не создаст дублей)
with open('location.csv', newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        Location.objects.update_or_create(
            id=row['id'],
            defaults={'name': row['name']}
        )

# 2. Category
category_names = {
    '1': 'Котики',
    '2': 'Песики',
    '3': 'Книги',
    '4': 'Растения',
    '5': 'Мебель и интерьер',
}
with open('category.csv', newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        Category.objects.update_or_create(
            id=row['id'],
            defaults={'name': category_names.get(row['id'], row['name'])}
        )

# 3. User
with open('user.csv', newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        user, _ = User.objects.update_or_create(
            id=row['id'],
            defaults={
                'first_name': row['first_name'],
                'last_name': row['last_name'],
                'username': row['username'],
                'password': row['password'],
                'role': row['role'],
                'age': row['age'],
            }
        )
        if row['location_id']:
            user.location.set([row['location_id']])  # M2M!

# 4. Ads
with open('ad.csv', newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        Ads.objects.update_or_create(
            id=row['id'],
            defaults={
                'name': row['name'].strip(),
                'author_id': row['author_id'],
                'price': row['price'],
                'description': row['description'],
                'is_published': row['is_published'].strip().upper() == 'TRUE',
                'image': row['image'],
                'category_id': row['category_id'],
            }
        )

print("Готово")