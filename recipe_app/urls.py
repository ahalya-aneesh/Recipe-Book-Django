from django.urls import path 
from.views import *
urlpatterns=[
  path('', home, name='home'),

    path('display_register1/',display_register1,name='display_register1'),
    path('registeration/',registeration,name='registeration'),
    path('display_recipebook/',display_recipebook,name='display_recipebook'),
    path('login/',login,name='login'),
    path('display_add_recipe/',display_add_recipe,name='display_add_recipe'),
    path('display_recipe_table/',display_recipe_table,name='display_recipe_table'),
    path('add_recipe/',add_recipe,name='add_recipe'),
    path('edit_recipe/',edit_recipe,name='edit_recipe'),
    path('edit_recipe2/',edit_recipe2,name='edit_recipe2'),
    path('delete_recipe/',delete_recipe,name='delete_recipe'),
    path('update_profile/',update_profile,name='update_profile'),
    path('update/',update,name='update'),
    path('single_name/',single_name,name='single_name'),
    path('logout/',logout,name='logout'),
]