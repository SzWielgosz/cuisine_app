from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.hashers import make_password
from django.utils.translation import gettext_lazy as _
from recipes.models import Recipe
from users.models import User


class Comment(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='comments')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.author.username + "'s " + 'comment'


class Rating(models.Model):
    class Score(models.IntegerChoices):
        VERY_BAD = 1, 'Very bad'
        BAD = 2, 'Bad'
        OKAY = 3, 'Okay'
        GOOD = 4, 'Good'
        EXCELLENT = 5, 'Excellent'

    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='ratings')
    score = models.PositiveIntegerField(choices=Score.choices)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.author.username + "'s rating for " + self.recipe
