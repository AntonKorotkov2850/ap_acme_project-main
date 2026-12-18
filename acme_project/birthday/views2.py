from django.shortcuts import render,get_object_or_404,redirect
from .forms import BirthdayForm
from .utils import calculate_birthday_countdown
from .models import Birthday
from django.core.paginator import Paginator
from django.views.generic import ListView,CreateView,UpdateView,DeleteView,DetailView
from django.urls import reverse_lazy
def birthday(request,pk=None):
    if pk is not None:
        instance=get_object_or_404(Birthday,pk=pk)
    else:
        instance=None  
    form=BirthdayForm(request.POST or None,
    files=request.FILES or None,instance=instance,)
    context = {'form':form}
    if form.is_valid():
        form.save()
        birthday_countdown = calculate_birthday_countdown(
            # ...и передаём в неё дату из словаря cleaned_data.
            form.cleaned_data['birthday']
        )
        # Обновляем словарь контекста: добавляем в него новый элемент.
        context.update({'birthday_countdown': birthday_countdown})

    return render(request, 'birthday/birthday.html', context=context)
def birthday_list(request):
    birthdays=Birthday.objects.order_by('id')
    paginator=Paginator(birthdays,2)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    context={'page_obj':page_obj}
    return render(request,'birthday/birthday_list.html',context)
def delete_birthday(request,pk):
    instance=get_object_or_404(Birthday,pk=pk)
    form=BirthdayForm(instance=instance)
    context={'form':form}
    if request.method=='POST':
        instance.delete()
        return redirect('birthday:list')
    return render(request,'birthday/birthday.html',context)
class BirthdayMixin:
    model=Birthday
    form_class=BirthdayForm
    template_name='birthday/birthday.html'
    succes_url=reverse_lazy('birthday:list')
class BirthdayListView(ListView):
    model=Birthday
    ordering='id'
    paginate_by=2

class BirthdayCreateView(BirthdayMixin,CreateView):
    pass

class BirthdayUpdateView(BirthdayMixin,UpdateView):
    pass
class BirthdayDeleteView(DeleteView):
    model=Birthday
    template_name='birthday/delete.html'
    success_url=reverse_lazy('birthday:list')
class BirthdayDetailView(DetailView):
    model=Birthday
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['birthday_countdown']=calculate_birthday_countdown(self.object.birthday)
        return context
    
