from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Match, Team, Stadium
from .forms import MatchForm, TeamForm, StadiumForm

def home(request):
    upcoming_matches = Match.objects.filter(status='scheduled').order_by('date_time')[:5]
    recent_matches = Match.objects.filter(status='finished').order_by('-date_time')[:5]
    
    context = {
        'upcoming_matches': upcoming_matches,
        'recent_matches': recent_matches,
    }
    return render(request, 'home.html', context)

# Match Views
def match_list(request):
    query = request.GET.get('q', '')
    status = request.GET.get('status', '')
    
    matches = Match.objects.all()
    
    if query:
        matches = matches.filter(
            Q(home_team__name__icontains=query) |
            Q(away_team__name__icontains=query) |
            Q(stadium__name__icontains=query)
        )
    
    if status:
        matches = matches.filter(status=status)
    
    context = {
        'matches': matches,
        'query': query,
        'status': status,
    }
    return render(request, 'matches/match_list.html', context)

def match_detail(request, pk):
    match = get_object_or_404(Match, pk=pk)
    return render(request, 'matches/match_detail.html', {'match': match})

@login_required
def match_create(request):
    if request.method == 'POST':
        form = MatchForm(request.POST)
        if form.is_valid():
            match = form.save(commit=False)
            match.created_by = request.user
            match.save()
            messages.success(request, 'Match created successfully!')
            return redirect('match_detail', pk=match.pk)
    else:
        form = MatchForm()
    
    return render(request, 'matches/match_form.html', {'form': form, 'title': 'Create Match'})

@login_required
def match_update(request, pk):
    match = get_object_or_404(Match, pk=pk)
    
    if request.method == 'POST':
        form = MatchForm(request.POST, instance=match)
        if form.is_valid():
            form.save()
            messages.success(request, 'Match updated successfully!')
            return redirect('match_detail', pk=match.pk)
    else:
        form = MatchForm(instance=match)
    
    return render(request, 'matches/match_form.html', {'form': form, 'title': 'Update Match'})

@login_required
def match_delete(request, pk):
    match = get_object_or_404(Match, pk=pk)
    
    if request.method == 'POST':
        match.delete()
        messages.success(request, 'Match deleted successfully!')
        return redirect('match_list')
    
    return render(request, 'matches/match_confirm_delete.html', {'match': match})

# Team Views
def team_list(request):
    teams = Team.objects.all()
    return render(request, 'matches/team_list.html', {'teams': teams})

def team_detail(request, pk):
    team = get_object_or_404(Team, pk=pk)
    home_matches = team.home_matches.all()[:5]
    away_matches = team.away_matches.all()[:5]
    
    context = {
        'team': team,
        'home_matches': home_matches,
        'away_matches': away_matches,
    }
    return render(request, 'matches/team_detail.html', context)

@login_required
def team_create(request):
    if request.method == 'POST':
        form = TeamForm(request.POST, request.FILES)
        if form.is_valid():
            team = form.save()
            messages.success(request, 'Team created successfully!')
            return redirect('team_detail', pk=team.pk)
    else:
        form = TeamForm()
    
    return render(request, 'matches/team_form.html', {'form': form, 'title': 'Create Team'})

@login_required
def team_update(request, pk):
    team = get_object_or_404(Team, pk=pk)
    
    if request.method == 'POST':
        form = TeamForm(request.POST, request.FILES, instance=team)
        if form.is_valid():
            form.save()
            messages.success(request, 'Team updated successfully!')
            return redirect('team_detail', pk=team.pk)
    else:
        form = TeamForm(instance=team)
    
    return render(request, 'matches/team_form.html', {'form': form, 'title': 'Update Team'})

@login_required
def team_delete(request, pk):
    team = get_object_or_404(Team, pk=pk)
    
    if request.method == 'POST':
        team.delete()
        messages.success(request, 'Team deleted successfully!')
        return redirect('team_list')
    
    return render(request, 'matches/team_confirm_delete.html', {'team': team})

# Stadium Views
def stadium_list(request):
    stadiums = Stadium.objects.all()
    return render(request, 'matches/stadium_list.html', {'stadiums': stadiums})

def stadium_detail(request, pk):
    stadium = get_object_or_404(Stadium, pk=pk)
    matches = stadium.matches.all()[:10]
    
    context = {
        'stadium': stadium,
        'matches': matches,
    }
    return render(request, 'matches/stadium_detail.html', context)

@login_required
def stadium_create(request):
    if request.method == 'POST':
        form = StadiumForm(request.POST, request.FILES)
        if form.is_valid():
            stadium = form.save()
            messages.success(request, 'Stadium created successfully!')
            return redirect('stadium_detail', pk=stadium.pk)
    else:
        form = StadiumForm()
    
    return render(request, 'matches/stadium_form.html', {'form': form, 'title': 'Create Stadium'})

@login_required
def stadium_update(request, pk):
    stadium = get_object_or_404(Stadium, pk=pk)
    
    if request.method == 'POST':
        form = StadiumForm(request.POST, request.FILES, instance=stadium)
        if form.is_valid():
            form.save()
            messages.success(request, 'Stadium updated successfully!')
            return redirect('stadium_detail', pk=stadium.pk)
    else:
        form = StadiumForm(instance=stadium)
    
    return render(request, 'matches/stadium_form.html', {'form': form, 'title': 'Update Stadium'})

@login_required
def stadium_delete(request, pk):
    stadium = get_object_or_404(Stadium, pk=pk)
    
    if request.method == 'POST':
        stadium.delete()
        messages.success(request, 'Stadium deleted successfully!')
        return redirect('stadium_list')
    
    return render(request, 'matches/stadium_confirm_delete.html', {'stadium': stadium})