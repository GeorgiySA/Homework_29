from rest_framework import serializers

from ads.models import Ads, Category


class AdsListSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(
        read_only=True,
        slug_field='name'
    )

    class Meta:
        model = Ads
        fields = '__all__'


class AdsDetailSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(
        read_only=True,
        slug_field='name'
    )

    class Meta:
        model = Ads
        fields = '__all__'


class AdsCreateSerializers(serializers.ModelSerializer):

    class Meta:
        model = Ads
        fields = '__all__'


class AdsUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ads
        fields = '__all__'


class AdsSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(required=False, allow_null=True)

    class Meta:
        model = Ads
        fields = ['id', 'name', 'image']
        read_only_fields = ['id']


class AdsDestroySerializer(serializers.ModelSerializer):

    class Meta:
        model = Ads
        fields = ['id']
