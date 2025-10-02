from django.db import models

# Create your models here.
class Convo(models.Model):
    question = models.CharField(max_length=1000)
    answer = models.CharField(max_length=1000)
    first_favourite_food = models.CharField(max_length=200)
    second_favourite_food = models.CharField(max_length=200)
    third_favourite_food = models.CharField(max_length=200)
    vegans_vegetarian = models.BooleanField()

    def print_lengths(self):
        return {
            'question_length': len(self.question),
            'answer_length': len(self.answer),
            'food1_length': len(self.first_favourite_food),
            'food2_length': len(self.second_favourite_food),
            'food3_length': len(self.third_favourite_food)
        }