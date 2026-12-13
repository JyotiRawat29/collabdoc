from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15, unique = True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

class Workspace(models.Model):
    name = models.CharField(max_length=254,unique=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='members')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class WorkspaceMember(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('editor', 'Editor'),
        ('viewer', 'Viewer'),
    ]
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workspace_memberships')
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
       constraints = [
            models.UniqueConstraint(fields=['workspace', 'user'], name='unique_workspace_member')
        ]

    def __str__(self):
        return f"{self.user.username} in {self.workspace.name}"

class Document(models.Model):
    DOCUMENT_TYPE_CHOICES = [
        ('Draft', 'Draft'),
        ('Published', 'Published'),
    ]
    title = models.CharField(max_length=254)
    content = models.TextField()
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name='documents')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_documents')
    status = models.CharField(max_length=50, choices=DOCUMENT_TYPE_CHOICES, default='Draft')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class DocumentVersion(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='versions')
    version_number = models.IntegerField()
    content = models.TextField()
    saved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='saved_versions')
    saved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Version {self.version_number} of {self.document.title}"

class Comment(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='comments')
    content = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_comments')

    def __str__(self):
        return f"Comment by {self.author.username} on {self.document.title}"

class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)
    documents = models.ManyToManyField(Document, related_name='tags', blank = True)

    def __str__(self):
        return self.name

class AuditLog(models.Model):
    model_name = models.CharField(max_length=100)
    action = models.CharField(max_length=50)
    actor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='audit_logs')
    object_id = models.PositiveIntegerField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.action} on {self.document.title} by {self.performed_by.username}"