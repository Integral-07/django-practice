from django.urls import path
from .views import ItemList, ItemBuyView

app_name='shoppinglist'
urlpatterns = [
    path('list/', ItemList.as_view(),name='list'),
    path('buy/<int:pk>/', ItemBuyView.as_view(), name='buy'),
]