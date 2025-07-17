from django.urls import path
from . import views

urlpatterns = [
     path("", views.blog, name="blog"),
     path('category/<int:category_id>/', views.category, name='category'),#- `<int:category_id>` indica que en esa parte de la URL se espera un número entero.
# - Ese número se captura y se pasa como argumento llamado `category_id` a la vista `views.category`.
]
