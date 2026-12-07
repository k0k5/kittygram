from rest_framework import serializers

from .models import Cat, Owner, Achievement, AchievementCat



class AchivementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Achievement
        fields = ('id', 'name')



class CatSerializer(serializers.ModelSerializer):
    # owner = serializers.StringRelatedField(read_only=True)
    achievements = AchivementSerializer(many=True, required=False)

    class Meta:
        model = Cat
        fields = ('id', 'name', 'color', 'birth_year', 'owner', 'achivement')

    def create(self, validated_data):
        if 'achivements' not in self.initial_data:
            cat = Cat.objects.create(**validated_data)
            return cat
        
        achievements = validated_data.pop('achivement')
        cat = Cat.objects.create(**validated_data)
        for achievement in self.achievements:
            current_achivement, status = Achievement.objects.grt_or_create(**self.achievement)
            AchievementCat.objects.create(achivement=current_achivement, cat=cat)
        return cat



class OwnerSerializer(serializers.ModelSerializer):
    cats = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        model = Owner
        fields = ('first_name', 'last_name', 'cats')
