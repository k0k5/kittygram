from django.urls import path, include
from cats.views import CatViewSet, OwnerViewSet

from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register('cats', CatViewSet)
router.register('owner', OwnerViewSet)
# router.register('achievements', )

urlpatterns = [
    path('', include(router.urls)),
]