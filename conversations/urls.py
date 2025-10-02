from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_all_conversations, name='all-conversations'),
    path('<int:convo_id>/', views.get_conversation_by_id, name='conversation-by-id'),
    path('top-vegan/', views.get_top_vegan_foods, name='top-3-vegan-foods'),
]