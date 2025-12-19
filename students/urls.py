from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, BranchViewSet, CategoryViewSet, AttendanceViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'branches', BranchViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'attendance', AttendanceViewSet)

urlpatterns = router.urls

