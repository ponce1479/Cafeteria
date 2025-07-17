from django.urls import path
from . import views

urlpatterns = [
    path('sample/', views.sample, name='sample'),
    path('<int:page_id>/<slug:page_slug>/', views.page, name="page"),

]