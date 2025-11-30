from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.

def home(request):
    content = "<html><body><h1>Welcome to Urmee's first Django Project's App Little Lemon restaurant!</h1></body></html>"
    return HttpResponse(content)

def menu(request):
    content = """<html><body><h1 style= "color: #F4CE14"> Little Lemon restaurant's menu! </h1></body></html>"""
    return HttpResponse(content)

def httpdetails(request):
    path = request.path
    scheme = request.scheme
    method = request.method
    address = request.META['REMOTE_ADDR']
    user_agent = request.META['HTTP_USER_AGENT']
    path_info = request.path_info



    msg = f"""<br>
        <br>PAth: {path}
        <br>Address: {address}
        <br>Scheme: {scheme}
        <br>Method: {method}
        <br>User_agent: {user_agent}
        <br>Path_info: {path_info}
        
    """
    return HttpResponse(msg, content_type= 'text/html', charset= 'utf-8')

def menuitems(request, dish):
    items = {
        'pasta' : 'Pasta is an Italian staple food, typically made from an unleavened dough of durum wheat flour mixed with water or eggs, and formed into various shapes.',
        'falafal' : 'Falafel is a Middle Eastern dish of deep-fried balls or patties made from ground chickpeas or fava beans, combined with herbs and spices.',
        'cheesecake' : 'Cheesecake is a dessert consisting of one or more layers, with the main, thick layer being a mix of soft fresh cheese, eggs, and sugar, often set on a crust made from crushed cookies or graham crackers.'
    }

    description = items[dish]

    return HttpResponse(f'<h2> {dish} </h2>' + description)

def fullmenu(request):
    items = {'Pasta', 'Falafal', 'Cheesecake'}
    item_list_html = "".join([f'<li>{item}</li>' for item in items])
    
    html_content = f"""
        <h1>Full Menu</h1>
        <ul>
            {item_list_html}
        </ul>
    """
    return HttpResponse(html_content)
