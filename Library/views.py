from django.shortcuts import render,HttpResponse,redirect
from .models import Book
from .forms import BookForm

# Create your views here.

def home(request):
    template_path = 'Library_template/home.html'
    return render(request,template_path)


def book_form(request):
    form = BookForm()

    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('book_form_url')

    template_path = 'Library_template/lib_form.html'
    context = {'form': form}
    return render(request,template_path,context)

def show_record(request):
    form = Book.objects.all()

    author = request.GET.get('author')
    genre = request.GET.get('genre')
    year = request.GET.get('year')
    sort = request.GET.get('sort')

    if author:
        form = form.filter(author__icontains=author)

    if genre:
        form = form.filter(genre=genre)

    if year:
        form = form.filter(publication_year__year=year)

    # ✅ SAFE SORTING
    allowed_sort_fields = [
        'title',
        'publication_year',
        '-publication_year',
        'copies',
        '-copies'
    ]

    if sort in allowed_sort_fields:
        form = form.order_by(sort)

    template_path = 'Library_template/show.html'
    context = {'form': form}
    return render(request, template_path, context)



def view(request,pk):
    form = Book.objects.get(pk=pk)
    template_path = 'Library_template/view.html'
    context = {'form':form}
    return render(request,template_path,context)



def update(request,pk):
    book = Book.objects.get(pk = pk)

    if request.method == 'POST':
        form = BookForm(request.POST,instance = book)
        if form.is_valid():
            form.save()
            return redirect('show_record_url')
    else:
        form = BookForm(instance=book)

    template_path = 'Library_template/update.html'
    context = {'form':form}
    return render(request,template_path,context)



def delete(request,pk):
    book = Book.objects.get(pk = pk)
    book.delete()
    return redirect('show_record_url')


def about(request):
    return render(request, 'Library_template/about.html')

def contact(request):
    return render(request, 'Library_template/contact.html')

