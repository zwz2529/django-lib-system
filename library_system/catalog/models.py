from django.db import models


class Author(models.Model):
    first_name = models.CharField('Имя', max_length=50)
    last_name = models.CharField('Фамилия', max_length=50)
    photo = models.ImageField('Фото автора', upload_to='authors/', null=True, blank=True)
    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Genre(models.Model):
    name = models.CharField('Название жанра', max_length=50)

    def __str__(self):
        return self.name


class Book(models.Model):
    COVER_CHOICES = [
        ('HARD', 'Твердая обложка'),
        ('SOFT', 'Мягкая обложка'),
        ('EBOOK', 'Электронная книга'),
    ]

    title = models.CharField('Название книги', max_length=150)
    published_date = models.DateField('Дата публикации')
    price = models.DecimalField('Цена', max_digits=6, decimal_places=2)
    is_available = models.BooleanField('В наличии', default=True)
    cover_type = models.CharField('Тип обложки', max_length=10, choices=COVER_CHOICES, default='HARD')
    # 新增这一行：图书封面
    cover_image = models.ImageField('Обложка книги', upload_to='books/', null=True, blank=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, verbose_name='Автор')
    genres = models.ManyToManyField(Genre, verbose_name='Жанры')

    def __str__(self):
        return self.title


class BookDetail(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE, related_name='details')
    isbn = models.CharField('ISBN', max_length=20)
    pages = models.IntegerField('Количество страниц')
    description = models.TextField('Описание', blank=True)

    def __str__(self):
        return f"Детали: {self.book.title}"


from django.db import models

# Create your models here.
