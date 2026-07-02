from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Bounty


class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['id', 'username', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user


class BountySerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Bounty
        fields = ['id', 'target_name', 'reward', 'status', 'owner', 'created_at', 'updated_at']
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']

    def validate_reward(self, value):
        if value <= 0:
            raise serializers.ValidationError("Reward must be a positive number.")
        return value

    def validate_status(self, value):
        if value not in ('wanted', 'captured'):
            raise serializers.ValidationError("Status must be 'wanted' or 'captured'.")
        return value
