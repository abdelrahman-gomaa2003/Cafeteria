from django import forms
from django.contrib.auth.models import User
from .models import UserProfile

class CustomUserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput)
    profile_image = forms.ImageField(required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name')

    def clean_password2(self):
        pw1 = self.cleaned_data.get("password1")
        pw2 = self.cleaned_data.get("password2")
        if pw1 != pw2:
            raise forms.ValidationError("Passwords don't match")
        return pw2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
            profile_image = self.cleaned_data.get('profile_image')

            # اتأكد أن UserProfile مش موجود بالفعل
            profile, created = UserProfile.objects.get_or_create(user=user)

            # لو في صورة جديدة، حدثها
            if profile_image:
                profile.profile_image = profile_image
                profile.save()

        return user
