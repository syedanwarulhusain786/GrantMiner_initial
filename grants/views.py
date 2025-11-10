from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import Grant, Match
from .serializers import GrantSerializer, MatchSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
import random


@login_required
def grants_list_view(request):
    """View to display all grants"""
    grants = Grant.objects.all()
    
    # Pagination
    paginator = Paginator(grants, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'grants': page_obj,
        'page_obj': page_obj,
    }
    
    return render(request, 'grants/grants_list.html', context)


@login_required
def grant_detail_view(request, grant_id):
    """View to display grant details"""
    grant = get_object_or_404(Grant, id=grant_id)
    
    context = {
        'grant': grant,
    }
    
    return render(request, 'grants/grant_detail.html', context)


@login_required
def matches_view(request):
    """View to display user's grant matches"""
    matches = Match.objects.filter(user=request.user).order_by('-match_score')
    
    # Pagination
    paginator = Paginator(matches, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'matches': page_obj,
        'page_obj': page_obj,
    }
    
    return render(request, 'grants/matches.html', context)


# API Views
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_grants_list(request):
    """API endpoint to get all grants"""
    grants = Grant.objects.all()
    serializer = GrantSerializer(grants, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_grant_detail(request, grant_id):
    """API endpoint to get grant details"""
    grant = get_object_or_404(Grant, id=grant_id)
    serializer = GrantSerializer(grant)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def api_matches(request):
    """API endpoint to get user's matches"""
    matches = Match.objects.filter(user=request.user).order_by('-match_score')
    serializer = MatchSerializer(matches, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def api_generate_matches(request):
    """API endpoint to generate matches for user (dummy implementation)"""
    # This is a placeholder for the actual matching algorithm
    user = request.user
    grants = Grant.objects.all()
    
    # Create dummy matches
    matches_created = 0
    for grant in grants[:5]:  # Limit to first 5 grants for demo
        match_score = random.uniform(0.6, 0.95)  # Random score between 0.6 and 0.95
        match, created = Match.objects.get_or_create(
            user=user,
            grant=grant,
            defaults={'match_score': match_score}
        )
        if created:
            matches_created += 1
    
    return Response({
        'message': f'Generated {matches_created} new matches',
        'matches_created': matches_created
    })
