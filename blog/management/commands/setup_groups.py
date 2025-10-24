from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission

class Command(BaseCommand):
    def handle(self, *args, **options):
        # Create groups
        admin_group, created = Group.objects.get_or_create(name='Admin')
        user_group, created = Group.objects.get_or_create(name='User')

        # Assign permissions (admins can add/change/delete posts; users can only view)
        post_permissions = Permission.objects.filter(content_type__app_label='blog', content_type__model='post')
        admin_group.permissions.set(post_permissions)  # Full CRUD for posts
        user_group.permissions.set([])  # No post permissions for regular users

        self.stdout.write('Groups and permissions set up.')