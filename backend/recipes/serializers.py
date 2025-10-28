from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField
from .models import Category, Recipe, Ingredient, RecipeIngredient
from users.serializers import UserSerializer


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class IngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = ['id', 'name', 'description']


class RecipeIngredientSerializer(serializers.ModelSerializer):
    ingredient = IngredientSerializer()
    class Meta:
        model = RecipeIngredient
        fields = ['id', 'ingredient', 'quantity', 'unit', 'note']


class RecipeIngredientWriteSerializer(serializers.ModelSerializer):
    ingredient_id = serializers.PrimaryKeyRelatedField(queryset=Ingredient.objects.all())
    class Meta:
        model = RecipeIngredient
        fields = ['ingredient_id', 'quantity', 'unit', 'note']


class RecipeSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    category = PrimaryKeyRelatedField(queryset=Category.objects.all())
    ingredients = RecipeIngredientSerializer(many=True, read_only=True, source='recipeingredient_set')

    class Meta:
        model = Recipe
        fields = [
            'id', 'image', 'category', 'name', 'description', 'author',
            'created_at', 'updated_at', 'prep_time', 'prep_time_unit',
            'cook_time', 'cook_time_units', 'servings', 'ingredients'
        ]


class RecipeWriteSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    category = PrimaryKeyRelatedField(queryset=Category.objects.all())
    ingredients = RecipeIngredientWriteSerializer(many=True, write_only=True)

    class Meta:
        model = Recipe
        fields = ['id', 'image', 'category', 'name', 'description', 'author',
                  'created_at', 'updated_at', 'prep_time', 'prep_time_unit',
                  'cook_time', 'cook_time_units', 'servings', 'ingredients']

    def create(self, validated_data):
        ingredients_data = validated_data.pop('ingredients')
        recipe = Recipe.objects.create(**validated_data)

        for item in ingredients_data:
            ingredient = Ingredient.objects.get(id=item['ingredient_id'])
            RecipeIngredient.objects.create(
                recipe=recipe,
                ingredient=ingredient,
                quantity=item['quantity'],
                unit=item['unit'],
                note=item.get('note', '')
            )

        return recipe

    def validate(self, attrs):
        if len(attrs['ingredients']) < 2:
            raise serializers.ValidationError('You must provide at least 2 ingredients')
        return attrs