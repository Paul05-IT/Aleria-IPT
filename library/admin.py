from django.contrib import admin
from .models import Library, Author, Book, Member, Borrow

@admin.register(Library)
class LibraryAdmin(admin.ModelAdmin):
    list_display = ['library_id', 'library_name', 'address']
    search_fields = ['library_name']

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['author_id', 'author_name']
    search_fields = ['author_name']

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['book_id', 'title', 'isbn', 'author', 'library']
    search_fields = ['title', 'isbn']
    list_filter = ['library', 'author']

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['member_id', 'name', 'contact_no']
    search_fields = ['name']

@admin.register(Borrow)
class BorrowAdmin(admin.ModelAdmin):
    list_display = ['borrow_id', 'member', 'book', 'borrow_date', 'return_date']
    list_filter = ['borrow_date', 'return_date']
    search_fields = ['member__name', 'book__title']
