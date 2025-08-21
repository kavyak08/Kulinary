from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import CategoryDb
# Register your models here.


@admin.register(CategoryDb)
class CategoryDbAdmin(admin.ModelAdmin):
    list_display = ('Category', 'Description')
    search_fields = ('Category',)