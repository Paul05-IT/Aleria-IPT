from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('libraries/', views.library_list, name='library_list'),
    path('libraries/create/', views.create_library, name='create_library'),
    path('libraries/update/<int:library_id>/', views.update_library, name='update_library'),
    path('libraries/delete/<int:library_id>/', views.delete_library, name='delete_library'),
    path('authors/', views.author_list, name='author_list'),
    path('authors/create/', views.create_author, name='create_author'),
    path('authors/update/<int:author_id>/', views.update_author, name='update_author'),
    path('authors/delete/<int:author_id>/', views.delete_author, name='delete_author'),
    path('books/', views.book_list, name='book_list'),
    path('books/create/', views.create_book, name='create_book'),
    path('books/update/<int:book_id>/', views.update_book, name='update_book'),
    path('books/delete/<int:book_id>/', views.delete_book, name='delete_book'),
    path('members/', views.member_list, name='member_list'),
    path('members/create/', views.create_member, name='create_member'),
    path('members/update/<int:member_id>/', views.update_member, name='update_member'),
    path('members/delete/<int:member_id>/', views.delete_member, name='delete_member'),
    path('borrows/', views.borrow_list, name='borrow_list'),
    path('borrows/create/', views.create_borrow, name='create_borrow'),
    path('borrows/update/<int:borrow_id>/', views.update_borrow, name='update_borrow'),
    path('borrows/delete/<int:borrow_id>/', views.delete_borrow, name='delete_borrow'),
]
