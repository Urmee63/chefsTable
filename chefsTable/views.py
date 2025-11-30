from django.http import HttpResponse
from django.urls import reverse

def handler404(request, exception):

    homepage_url = reverse('home')

    html_content = f"""
    <h1>404: Page not Found! </h1> 
    <br><br> 
    <button onclick="window.location.href='{homepage_url}'"> 
        Go to Homepage 
    </button>
    """
    return HttpResponse(html_content)