from django.shortcuts import render, redirect
from django.urls import reverse
from django.core.mail import EmailMessage
from .forms import ContactForm

# Create your views here.
def contact(request):
    # print("Tipo de petición: {}".format(request.method))
    contact_form = ContactForm()
    if request.method =='POST':
        contact_form = ContactForm(data=request.POST)
        if contact_form.is_valid():
            name =request.POST.get("name", "")
            email = request.POST.get("email", "")
            content = request.POST.get("content", "")
            email = EmailMessage(
                "La Caffettiera: Nuevo mensaje de contacto",
                "De {} <{}>\n\nEscribió:\n\n{}".format(name, email, content),
                "no-contestar@inbox.mailtrap.io",
                ["ponce.tommy@gmail.com"],
                reply_to=[email],
            )
            try:
                email.send()
                return redirect(reverse('contact')+"?ok")
            except:
                print("Error al enviar el correo")
                return redirect(reverse('contact')+"?fail")
            # Aquí podrías enviar un correo o guardar la información en la base de datos
            #return redirect(reverse('contact')+"?ok")
        
    return render(request, "contact/contact.html", {"form": contact_form})
    # return HttpResponse("<h1>Contacto</h1>" + cadena)