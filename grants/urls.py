from django.urls import path
from . import views

app_name = 'grants'

urlpatterns = [
    # Web views
    path('', views.grants_list_view, name='grants_list'),
    path('<uuid:grant_id>/', views.grant_detail_view, name='grant_detail'),
    path('matches/', views.matches_view, name='matches'),
    
    # API endpoints
    path('api/grants/', views.api_grants_list, name='api_grants_list'),
    path('api/grants/<uuid:grant_id>/', views.api_grant_detail, name='api_grant_detail'),
    path('api/matches/', views.api_matches, name='api_matches'),
    path('api/generate-matches/', views.api_generate_matches, name='api_generate_matches'),
]

