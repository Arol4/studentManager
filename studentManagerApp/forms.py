from django import forms
class LoginForm(forms.Form):
    roles=[   
    ('etudiant','Étudiant'),
    ('enseignant','Enseignant'),
    ('administrateur','Administrateur'),
    ]
    email=forms.EmailField(widget=forms.EmailInput(attrs={"placeholder":"Entrez votre email"}),label="Email")
    password=forms.CharField(widget=forms.PasswordInput(attrs={"placeholder":"Entrez votre mot de passe"}),label="Mot de passe")
    role=forms.ChoiceField(
        choices=roles,
        label="Rôle"
    )
