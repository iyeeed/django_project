from django.contrib import admin
from .models import Stadium, Team, Match

@admin.register(Stadium)
class StadiumAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'capacity', 'created_at']
    search_fields = ['name', 'location']
    list_filter = ['created_at']

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'founded_year', 'manager', 'created_at']
    search_fields = ['name', 'city', 'manager']
    list_filter = ['city', 'created_at']

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['home_team', 'away_team', 'stadium', 'date_time', 'status', 'home_score', 'away_score']
    search_fields = ['home_team__name', 'away_team__name', 'stadium__name']
    list_filter = ['status', 'date_time', 'stadium']
    date_hierarchy = 'date_time'
    readonly_fields = ['created_by', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Teams', {
            'fields': ('home_team', 'away_team')
        }),
        ('Match Details', {
            'fields': ('stadium', 'date_time', 'status', 'referee')
        }),
        ('Score', {
            'fields': ('home_score', 'away_score')
        }),
        ('Additional Info', {
            'fields': ('attendance', 'notes')
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )