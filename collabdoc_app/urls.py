from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, WorkspaceViewSet, DocumentViewSet, CommentViewSet, TagViewSet, AuditLogViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='users')
router.register(r'workspaces', WorkspaceViewSet, basename='workspaces')
router.register(r'documents', DocumentViewSet, basename='documents')
router.register(r'comments', CommentViewSet, basename='comments')
router.register(r'tags', TagViewSet, basename='tags')
router.register(r'audit-logs', AuditLogViewSet, basename='audit-logs')

urlpatterns = [
    path('', include(router.urls)),
]
