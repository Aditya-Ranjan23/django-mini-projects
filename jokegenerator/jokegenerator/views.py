from django.shortcuts import render
import requests

JOKE_API_URL = 'https://official-joke-api.appspot.com/random_joke'


def rand_joke(request):
    try:
        response = requests.get(JOKE_API_URL, timeout=5)
        response.raise_for_status()
        data = response.json()
        setup = data.get('setup', '')
        punchline = data.get('punchline', '')
        return render(request, 'joke.html', {
            'setup': setup,
            'punchline': punchline,
            'error': None,
        })
    except (requests.RequestException, ValueError, KeyError) as e:
        return render(request, 'joke.html', {
            'setup': None,
            'punchline': None,
            'error': 'Could not load a joke. Try again!',
        })
