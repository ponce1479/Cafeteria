from django.shortcuts import render, HttpResponse
# cadena = '<h2><a href="/">Volver al inicio</a></h2>'
# Create your views here.
def home(request):
    return render(request, "core/home.html")
    # return HttpResponse("""<h1>Hola, bienvenido a mi sitio web</h1>
    #                     <ul>
    #                         <li><a href="/about">Sobre nosotros</a></li>
    #                         <li><a href="/services">Servicios</a></li>
    #                         <li><a href="/store">Tienda</a></li>
    #                         <li><a href="/blog">Blog</a></li>
    #                         <li><a href="/contact">Contacto</a></li>
    #                         <li><a href="/sample">Vista de muestra</a></li>
    #                     </ul>""")

def about(request):
    return render(request, "core/about.html")
    # return HttpResponse("<h1>Sobre nosotros</h1>"+cadena)


def store(request):
    return render(request, "core/store.html")
    # return HttpResponse("<h1>Tienda</h1>" + cadena)




