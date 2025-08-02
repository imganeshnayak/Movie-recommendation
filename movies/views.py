
from django.shortcuts import render

from .recommender_engine import recommend_movies

import datetime

def recommender_view(request):
    recommendations = None
    if request.method == 'POST':
        title = request.POST.get('title')
        recommendations = recommend_movies(title)
    return render(request, 'movies/recommender.html', {
        'recommendations': recommendations,
        'now': datetime.datetime.now(),
    })
