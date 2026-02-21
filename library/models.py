from django.db import models

class Library(models.Model):
    library_id = models.AutoField(primary_key=True)
    library_name = models.CharField(max_length=200)
    address = models.CharField(max_length=300)
    
    def __str__(self):
        return self.library_name
    
    class Meta:
        db_table = 'library'
        verbose_name_plural = 'Libraries'

class Author(models.Model):
    author_id = models.AutoField(primary_key=True)
    author_name = models.CharField(max_length=200)
    
    def __str__(self):
        return self.author_name
    
    class Meta:
        db_table = 'author'

class Book(models.Model):
    book_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=300)
    isbn = models.CharField(max_length=20)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    library = models.ForeignKey(Library, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title
    
    class Meta:
        db_table = 'book'

class Member(models.Model):
    member_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=200)
    contact_no = models.CharField(max_length=20)
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'member'

class Borrow(models.Model):
    borrow_id = models.AutoField(primary_key=True)
    borrow_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.member.name} - {self.book.title}"
    
    class Meta:
        db_table = 'borrow'
