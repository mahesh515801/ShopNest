from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django import forms


# ==========================
# REGISTRATION
# ==========================

def register(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Account created successfully! Please log in.'
            )

            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


# ==========================
# EDIT PROFILE FORM
# ==========================

class EditProfileForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

        widgets = {
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Enter first name'
            }),

            'last_name': forms.TextInput(attrs={
                'placeholder': 'Enter last name'
            }),

            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email address'
            }),
        }


# ==========================
# EDIT PROFILE VIEW
# ==========================

@login_required
def edit_profile(request):

    if request.method == 'POST':
        form = EditProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your profile has been updated successfully!'
            )

            return redirect('my_account')

    else:
        form = EditProfileForm(instance=request.user)

    return render(request, 'accounts/edit_profile.html', {
        'form': form
    })