from django import forms
from .models import Article

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["title", "author", "content"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Введите заголовок"}),
            "author": forms.TextInput(attrs={"placeholder": "Ваше имя"}),
            "content": forms.Textarea(attrs={"rows": 8, "placeholder": "Текст публикации"}),
        }
