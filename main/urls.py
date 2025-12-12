from django.urls import path

from .views import home_view, DeleteAiView,DetailApiView,CreateApiView,UpdateApiView
urlpatterns = [
    path('', home_view),
    path('create/', CreateApiView),
    path('delete/<int:pk>/', DeleteAiView),
    path('detail/,int:pk>/', DetailApiView),
    path('update/<int:pk>/', UpdateApiView)
]