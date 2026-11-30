from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class Registro(UserCreationForm):

    first_name = forms.CharField(
        max_length=150,
        required=True,
        label="Nombre"
    )


    last_name = forms.CharField(
        max_length=150,
        required=True,
        label="Apellido"
    )


    email = forms.EmailField(
        required=True,
        label="Correo electrónico"
    )



    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2'
        ]


    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Este correo electrónico ya está registrado."
            )

        return email