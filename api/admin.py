from django.contrib import admin
from .models import CarBrand, Car

admin.site.register([CarBrand, Car])