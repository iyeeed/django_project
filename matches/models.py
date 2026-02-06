from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Stadium(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    capacity = models.IntegerField(validators=[MinValueValidator(100)])
    image = models.ImageField(upload_to='stadiums/', blank=True, null=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']

class Team(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='teams/', blank=True, null=True)
    founded_year = models.IntegerField(
        validators=[MinValueValidator(1800), MaxValueValidator(2100)],
        blank=True,
        null=True
    )
    city = models.CharField(max_length=100, blank=True)
    manager = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']

class Match(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('live', 'Live'),
        ('finished', 'Finished'),
        ('cancelled', 'Cancelled'),
    ]
    
    home_team = models.ForeignKey(
        Team, 
        on_delete=models.CASCADE, 
        related_name='home_matches'
    )
    away_team = models.ForeignKey(
        Team, 
        on_delete=models.CASCADE, 
        related_name='away_matches'
    )
    stadium = models.ForeignKey(
        Stadium, 
        on_delete=models.CASCADE, 
        related_name='matches'
    )
    date_time = models.DateTimeField()
    home_score = models.IntegerField(
        default=0, 
        validators=[MinValueValidator(0)]
    )
    away_score = models.IntegerField(
        default=0, 
        validators=[MinValueValidator(0)]
    )
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='scheduled'
    )
    referee = models.CharField(max_length=100, blank=True)
    attendance = models.IntegerField(
        validators=[MinValueValidator(0)], 
        blank=True, 
        null=True
    )
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='created_matches'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.home_team} vs {self.away_team} - {self.date_time.strftime('%Y-%m-%d')}"
    
    class Meta:
        ordering = ['-date_time']
        verbose_name_plural = "Matches"
        
    def clean(self):
        from django.core.exceptions import ValidationError
        if self.home_team == self.away_team:
            raise ValidationError("Home team and away team cannot be the same.")