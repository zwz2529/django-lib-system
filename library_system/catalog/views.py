from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import BookForm


# 1. 主页
def home(request):
    return render(request, 'catalog/home.html')


# 2. 列表页
def book_list(request):
    books = Book.objects.all()
    return render(request, 'catalog/book_list.html', {'books': books})


# 3. 详情页
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'catalog/book_detail.html', {'book': book})


# 4. 添加表单页
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')  # 保存成功后跳回列表页
    else:
        form = BookForm()

    return render(request, 'catalog/add_book.html', {'form': form})