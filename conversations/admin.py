from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Convo

@admin.register(Convo)
class ConvoAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_favourite_food', 'second_favourite_food', 
                   'third_favourite_food', 'vegans_vegetarian')
    list_filter = ('vegans_vegetarian',)
    search_fields = ('question', 'answer', 'first_favourite_food', 
                    'second_favourite_food', 'third_favourite_food')
    readonly_fields = ('question', 'answer')