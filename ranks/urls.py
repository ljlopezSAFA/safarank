from django.urls import path

from ranks.views import *

urlpatterns = [
    path('categories/', get_categories, name='list_categories'),
    path('categories/create/', create_category, name='create_category'),
    path('categories/<int:category_id>/update/', update_category, name='update_category'),
    path('categories/<int:category_id>/delete/',delete_category, name='delete_category'),

]