from django.db import transaction
from rest_framework import serializers
from .models import Document, Comment, DocumentVersion, Workspace, WorkspaceMember, User,Tag, AuditLog

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
    

class WorkspaceSerializer(serializers.ModelSerializer):
    #member_count = serializers.SerializerMethodField()

    def get_member_count(self, obj):
            return obj.members.count()
    class Meta:
        model = Workspace
        fields = '__all__'

    @transaction.atomic
    def create(self, validated_data):
        owner = validated_data["owner"]
        workspace = Workspace.objects.create(
            **validated_data
        )
        WorkspaceMember.objects.create(
            workspace=workspace,
            user=owner,
            role="admin"
        )
        #print(workspace.members.count())
        return workspace

class WorkspaceMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkspaceMember
        fields = '__all__'

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = '__all__'

class DocumentVersionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentVersion
        fields = '__all__'

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'

class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = '__all__'