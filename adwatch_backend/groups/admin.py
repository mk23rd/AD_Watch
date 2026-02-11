"""Admin configuration for AD groups."""

from django.contrib import admin

from .models import ADGroup, GroupMember


class GroupMemberInline(admin.TabularInline):
    """Inline display of group members."""
    model = GroupMember
    extra = 0


@admin.register(ADGroup)
class ADGroupAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "is_privileged", "members_count", "snapshot")
    list_filter = ("is_privileged", "snapshot")
    search_fields = ("name", "dn")
    inlines = [GroupMemberInline]


@admin.register(GroupMember)
class GroupMemberAdmin(admin.ModelAdmin):
    list_display = ("id", "group", "member_dn")
    search_fields = ("member_dn",)
