from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,required=True,label='Nombre',widget=forms.TextInput(attrs={
            'id':'nombre','class': 'form-control', 'placeholder': 'Nombre completo'}))
    
    email = forms.EmailField(
        max_length=100,label='Correo electrónico',required=True,widget=forms.EmailInput(attrs={
            'id':'email','class': 'form-control','placeholder': 'Correo electrónico'}))
    
    content = forms.CharField(
        max_length=200,label='Contenido',required=True,widget=forms.Textarea(attrs={
            'id':'mensaje','class': 'form-control', 'rows': 3, 'placeholder': 'Escribe tu mensaje aquí'}))