from django.contrib import admin

# Register your models here.
from.models import register_tb
admin.site.register(register_tb)

from.models import recipe_tb
admin.site.register(recipe_tb)