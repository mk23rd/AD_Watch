"""DRF serializers for AD groups."""

from rest_framework import serializers

from .models import ADGroup, GroupMember


class GroupMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = GroupMember
        fields = ["id", "member_dn", "member_type"]


class ADGroupSerializer(serializers.ModelSerializer):
    members = GroupMemberSerializer(many=True, read_only=True)

    class Meta:
        model = ADGroup
        fields = [
            "id",
            "snapshot",
            "dn",
            "name",
            "description",
            "is_privileged",
            "members_count",
            "members_hash",
            "members",
        ]
