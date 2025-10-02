from django.shortcuts import get_object_or_404, render
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Convo
from django.http import JsonResponse
@api_view(['GET'])
def get_top_vegan_foods(request):
    # Get all vegan/vegetarian conversations
    vegan_convos = Convo.objects.filter(vegans_vegetarian=True)
    
    # Collect all favorite foods
    all_foods = []
    for convo in vegan_convos:
        all_foods.extend([
            convo.first_favourite_food,
            convo.second_favourite_food,
            convo.third_favourite_food
        ])
    
    # Count frequency of each food
    food_count = {}
    for food in all_foods:
        if food:  # Check if food is not None
            food_count[food] = food_count.get(food, 0) + 1
    
    # Get top 3 foods
    top_foods = sorted(food_count.items(), key=lambda x: x[1], reverse=True)[:3]
    
    return Response({
        'count': len(top_foods),
        'results': [{'food': food, 'count': count} for food, count in top_foods]
    })

@api_view(['GET'])
def get_conversation_by_id(request, convo_id):
    convo = get_object_or_404(Convo, id=convo_id)
    
    response_data = {
        'id': convo.id,
        'favorite_foods': [
            convo.first_favourite_food,
            convo.second_favourite_food,
            convo.third_favourite_food
        ],
        'is_vegan_vegetarian': convo.vegans_vegetarian,
        'question': convo.question,
        'answer': convo.answer
    }
    
    return Response(response_data)

@api_view(['GET'])
def get_all_conversations(request):
    convos = Convo.objects.all()
    response_data = []
    
    for convo in convos:
        response_data.append({
            'id': convo.id,
            'favorite_foods': [
                convo.first_favourite_food,
                convo.second_favourite_food,
                convo.third_favourite_food
            ],
            'is_vegan_vegetarian': convo.vegans_vegetarian,
            'question': convo.question,
            'answer': convo.answer
        })
    
    return Response({
        'count': len(response_data),
        'results': response_data
    })