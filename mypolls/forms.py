from django import forms

class QuestionForm(forms.Form):
    question_text = forms.CharField(
        label='نص السؤال',
        max_length=200
    )
    image = forms.ImageField(label='صورة (اختياري)', required=False)