from django.urls import path
from . import views

urlpatterns = [
    # Match URLs
    path('matches/', views.match_list, name='match_list'),
    path('matches/<int:pk>/', views.match_detail, name='match_detail'),
    path('matches/create/', views.match_create, name='match_create'),
    path('matches/<int:pk>/update/', views.match_update, name='match_update'),
    path('matches/<int:pk>/delete/', views.match_delete, name='match_delete'),
    
    # Team URLs
    path('teams/', views.team_list, name='team_list'),
    path('teams/<int:pk>/', views.team_detail, name='team_detail'),
    path('teams/create/', views.team_create, name='team_create'),
    path('teams/<int:pk>/update/', views.team_update, name='team_update'),
    path('teams/<int:pk>/delete/', views.team_delete, name='team_delete'),
    
    # Stadium URLs
    path('stadiums/', views.stadium_list, name='stadium_list'),
    path('stadiums/<int:pk>/', views.stadium_detail, name='stadium_detail'),
    path('stadiums/create/', views.stadium_create, name='stadium_create'),
    path('stadiums/<int:pk>/update/', views.stadium_update, name='stadium_update'),
    path('stadiums/<int:pk>/delete/', views.stadium_delete, name='stadium_delete'),
]