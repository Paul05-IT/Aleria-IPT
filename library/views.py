from django.shortcuts import render, redirect, get_object_or_404
from .models import Library, Author, Book, Member, Borrow

def home(request):
    return render(request, 'library/home.html')

# Library CRUD
def library_list(request):
    libraries = Library.objects.all()
    return render(request, 'library/library_list.html', {'libraries': libraries})

def create_library(request):
    if request.method == 'POST':
        Library.objects.create(
            library_name=request.POST['library_name'],
            address=request.POST['address']
        )
        return redirect('library_list')
    return render(request, 'library/create_library.html')

def update_library(request, library_id):
    library = get_object_or_404(Library, library_id=library_id)
    if request.method == 'POST':
        library.library_name = request.POST['library_name']
        library.address = request.POST['address']
        library.save()
        return redirect('library_list')
    return render(request, 'library/update_library.html', {'library': library})

def delete_library(request, library_id):
    library = get_object_or_404(Library, library_id=library_id)
    if request.method == 'POST':
        library.delete()
        return redirect('library_list')
    return render(request, 'library/delete_library.html', {'library': library})

# Author CRUD
def author_list(request):
    authors = Author.objects.all()
    return render(request, 'library/author_list.html', {'authors': authors})

def create_author(request):
    if request.method == 'POST':
        Author.objects.create(author_name=request.POST['author_name'])
        return redirect('author_list')
    return render(request, 'library/create_author.html')

def update_author(request, author_id):
    author = get_object_or_404(Author, author_id=author_id)
    if request.method == 'POST':
        author.author_name = request.POST['author_name']
        author.save()
        return redirect('author_list')
    return render(request, 'library/update_author.html', {'author': author})

def delete_author(request, author_id):
    author = get_object_or_404(Author, author_id=author_id)
    if request.method == 'POST':
        author.delete()
        return redirect('author_list')
    return render(request, 'library/delete_author.html', {'author': author})

# Book CRUD
def book_list(request):
    books = Book.objects.all().select_related('author', 'library')
    return render(request, 'library/book_list.html', {'books': books})

def create_book(request):
    if request.method == 'POST':
        Book.objects.create(
            title=request.POST['title'],
            isbn=request.POST['isbn'],
            author_id=request.POST['author_id'],
            library_id=request.POST['library_id']
        )
        return redirect('book_list')
    authors = Author.objects.all()
    libraries = Library.objects.all()
    return render(request, 'library/create_book.html', {'authors': authors, 'libraries': libraries})

def update_book(request, book_id):
    book = get_object_or_404(Book, book_id=book_id)
    if request.method == 'POST':
        book.title = request.POST['title']
        book.isbn = request.POST['isbn']
        book.author_id = request.POST['author_id']
        book.library_id = request.POST['library_id']
        book.save()
        return redirect('book_list')
    authors = Author.objects.all()
    libraries = Library.objects.all()
    return render(request, 'library/update_book.html', {'book': book, 'authors': authors, 'libraries': libraries})

def delete_book(request, book_id):
    book = get_object_or_404(Book, book_id=book_id)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'library/delete_book.html', {'book': book})

# Member CRUD
def member_list(request):
    members = Member.objects.all()
    return render(request, 'library/member_list.html', {'members': members})

def create_member(request):
    if request.method == 'POST':
        Member.objects.create(
            name=request.POST['name'],
            contact_no=request.POST['contact_no']
        )
        return redirect('member_list')
    return render(request, 'library/create_member.html')

def update_member(request, member_id):
    member = get_object_or_404(Member, member_id=member_id)
    if request.method == 'POST':
        member.name = request.POST['name']
        member.contact_no = request.POST['contact_no']
        member.save()
        return redirect('member_list')
    return render(request, 'library/update_member.html', {'member': member})

def delete_member(request, member_id):
    member = get_object_or_404(Member, member_id=member_id)
    if request.method == 'POST':
        member.delete()
        return redirect('member_list')
    return render(request, 'library/delete_member.html', {'member': member})

# Borrow CRUD
def borrow_list(request):
    borrows = Borrow.objects.all().select_related('member', 'book')
    return render(request, 'library/borrow_list.html', {'borrows': borrows})

def create_borrow(request):
    if request.method == 'POST':
        Borrow.objects.create(
            borrow_date=request.POST['borrow_date'],
            return_date=request.POST.get('return_date') or None,
            member_id=request.POST['member_id'],
            book_id=request.POST['book_id']
        )
        return redirect('borrow_list')
    members = Member.objects.all()
    books = Book.objects.all()
    return render(request, 'library/create_borrow.html', {'members': members, 'books': books})

def update_borrow(request, borrow_id):
    borrow = get_object_or_404(Borrow, borrow_id=borrow_id)
    if request.method == 'POST':
        borrow.borrow_date = request.POST['borrow_date']
        borrow.return_date = request.POST.get('return_date') or None
        borrow.member_id = request.POST['member_id']
        borrow.book_id = request.POST['book_id']
        borrow.save()
        return redirect('borrow_list')
    members = Member.objects.all()
    books = Book.objects.all()
    return render(request, 'library/update_borrow.html', {'borrow': borrow, 'members': members, 'books': books})

def delete_borrow(request, borrow_id):
    borrow = get_object_or_404(Borrow, borrow_id=borrow_id)
    if request.method == 'POST':
        borrow.delete()
        return redirect('borrow_list')
    return render(request, 'library/delete_borrow.html', {'borrow': borrow})
