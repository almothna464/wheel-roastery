from django.utils import timezone
from django.shortcuts import get_object_or_404, render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Question, Choice
from .forms import QuestionForm
from django.contrib.auth.decorators import login_required

# 1. دالة الصفحة الرئيسية (هذي اللي ناقصة عندك!)
def index(request):
    questions = Question.objects.all()
    return render(request, 'index.html', {'questions': questions})

# 2. دالة تفاصيل السؤال
def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'detail.html', {'question': question})

# 3. دالة النتائج
def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, 'results.html', {'question': question})

# 4. دالة التصويت
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, Choice.DoesNotExist):
        return render(request, 'detail.html', {
            'question': question,
            'error_message': "يا الحبيب، لازم تختار إجابة أول!",
        })
    else:
        selected_choice.votes += 1
        selected_choice.save()
        return HttpResponseRedirect(reverse('results', args=(question.id,)))
    ...

@login_required
def add_question(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST, request.FILES)
        if form.is_valid():
            Question.objects.create(
                question_text=form.cleaned_data['question_text'],
                pub_date=timezone.now(),
                image=form.cleaned_data['image']
            )
            return HttpResponseRedirect('/mypolls/')
    else:
        form = QuestionForm()
    return render(request, 'add_question.html', {'form': form})
