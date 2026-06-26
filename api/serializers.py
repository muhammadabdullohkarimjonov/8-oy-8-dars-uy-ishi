from rest_framework import serializers
from .models import CarBrand, Car, Comment

class CarBrandSerializer(serializers.ModelSerializer):

    # cars = serializers.StringRelatedField(many=True)
    # cars = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    # cars = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='cars')
    # cars = serializers.SlugRelatedField(many=True, read_only=True, slug_field='model_name')

    url = serializers.HyperlinkedIdentityField(view_name='carbrand-detail')

    class Meta:
        model = CarBrand
        fields = ['id', 'name', 'url']

class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'
        depth = 1

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'text']