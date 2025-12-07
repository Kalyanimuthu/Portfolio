from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "w-full p-4 rounded-xl border-2 border-[var(--yellow)] focus:border-[var(--pink)] focus:outline-none",
                "placeholder": "Your Name"
            }),
            "email": forms.EmailInput(attrs={
                "class": "w-full p-4 rounded-xl border-2 border-[var(--yellow)] focus:border-[var(--pink)] focus:outline-none",
                "placeholder": "Your Email"
            }),
            "subject": forms.TextInput(attrs={
                "class": "w-full p-4 rounded-xl border-2 border-[var(--yellow)] focus:border-[var(--pink)] focus:outline-none",
                "placeholder": "Subject (optional)"
            }),
            "message": forms.Textarea(attrs={
                "class": "w-full p-4 rounded-xl border-2 border-[var(--yellow)] focus:border-[var(--pink)] focus:outline-none",
                "rows": 5,
                "placeholder": "Type your message..."
            }),
        }

    def clean_message(self):
        message = self.cleaned_data.get("message", "").strip()
        if len(message) < 5:
            raise forms.ValidationError("Message is too short.")
        return message
