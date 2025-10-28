from django.db import models
from users.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Recipe(models.Model):
    class TimeUnits(models.TextChoices):
        MINUTES = 'minutes'
        HOURS = 'hours'

    image = models.ImageField(upload_to='recipe_images/', blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=200)
    description = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes')
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)
    prep_time = models.PositiveIntegerField()
    prep_time_unit = models.CharField(max_length=10, choices=TimeUnits.choices, blank=True)
    cook_time = models.PositiveIntegerField()
    cook_time_units = models.CharField(max_length=10, choices=TimeUnits.choices, blank=True)
    servings = models.PositiveIntegerField()

    def __str__(self):
        return 'Recipe for ' + self.name


class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return 'Ingredient ' + self.name


class RecipeIngredient(models.Model):
    class Unit(models.TextChoices):
        GRAMS = 'g', 'Grams'
        KILOGRAMS = 'kg', 'Kilograms'
        MILLILITERS = 'ml', 'Milliliters'
        LITERS = 'l', 'Liters'
        PIECES = 'pcs', 'Pieces'
        CUPS = 'cups', 'Cups'
        TABLESPOONS = 'tbsp', 'Tablespoons'
        TEASPOONS = 'tsp', 'Teaspoons'

    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    unit = models.CharField(max_length=10, choices=Unit.choices)
    note = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        unique_together = ('recipe', 'ingredient')