from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet, ViewSet
from .models import Document, Comment, DocumentVersion, Workspace, WorkspaceMember, User, Tag, AuditLog
from .serializers import DocumentSerializer, CommentSerializer, DocumentVersionSerializer, WorkspaceSerializer, UserSerializer, WorkspaceMemberSerializer, TagSerializer, AuditLogSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from typing import override
from django.db.models import Count

# Create your views here.

class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class WorkspaceViewSet(ModelViewSet):
    queryset = Workspace.objects.all()
    serializer_class = WorkspaceSerializer

    @action(detail = True, methods = ['get', 'post'], url_path ='members')
    def members(self, request, pk = None):
        workspace = self.get_object()
        if request.method == 'GET':
            members = WorkspaceMember.objects.filter(workspace=workspace)
            serializer = WorkspaceMemberSerializer(members, many=True)
            return Response(serializer.data)
        
        if request.method == 'POST':
            user_id = request.data.get('user')
            role = request.data.get('role')

            user = User.objects.get(id=user_id)

            WorkspaceMember.objects.create(workspace=workspace, user=user, role=role)
            return Response({'status': 'member added'}, status=status.HTTP_201_CREATED)
    
    @action(detail = True, methods=['get'], url_path = 'summary')
    def summary(self, request, pk=None):
        workspace = self.get_object()
        #documents_count = Document.objects.filter(workspace=workspace).count() #workspace.documents.count()
        #member_count = WorkspaceMember.objects.filter(workspace=workspace).aggregate(total =count("id"))['total'] # wprkspace.members.count()
        #comment_count = Comment.objects.filter(document__workspace=workspace).count() #documents.comments.count()
        workspace_summary = Workspace.objects.filter(id=workspace.id).annotate(
                                                            member_count=Count("members"),
                                                            document_count=Count("documents")
                                                        ).first()

        #return Response({ 'workspace_id': workspace.id,
        #'workspace_name': workspace.name,
        #'document_count': documents_count,
        #'member_count': member_count,
        #'comment_count': comment_count})
        return Response({
        'workspace': workspace_summary.name,
        'member_count': workspace_summary.member_count,
        'document_count': workspace_summary.document_count
            })



class DocumentViewSet(ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

class TagViewSet(ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

class AuditLogViewSet(ModelViewSet):
    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer