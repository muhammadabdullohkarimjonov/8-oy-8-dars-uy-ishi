from django.urls import path, include
from .views import CarBrandViewSet, CarApiViewsSet
from rest_framework.routers import SimpleRouter

router = SimpleRouter()
router.register('brands', CarBrandViewSet)
router.register('cars', CarApiViewsSet)

urlpatterns = [
    path('', include(router.urls))
    # path('brands/', CarBrandViewSet.as_view({'get': 'list', 'post': 'create'})),
    # path('brands/<int:pk>/', CarBrandViewSet.as_view({
    #     'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'
    # })),

    # path('cars/', CarApiViews.as_view()),
    # path('cars/<int:pk>/', CarDetailViews.as_view()),
    #
    # path('cars/<int:car_id>/comments/', CommentApiViews.as_view()),
    # path('cars/<int:car_id>/comments/<int:pk>/', CommentDetailViews.as_view()),
]