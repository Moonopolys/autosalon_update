from django import forms

class CommentForm(forms.Form):
    text = forms.CharField(max_length=500, label="Izohi", widget=forms.TextInput(
        attrs={
            "style": "width: 63%; border-radius: 5px; padding: 10px; margin-bottom: 10px",
            "placeholder": "Izoh matni..."
        }
    ))
