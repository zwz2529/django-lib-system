from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'genres', 'published_date', 'price', 'cover_type', 'is_available', 'cover_image']
        # 让日期字段在网页上显示为日期选择器
        widgets = {
            'published_date': forms.DateInput(attrs={'type': 'date'}),
            'genres': forms.CheckboxSelectMultiple(), # 用复选框代替多选下拉菜单，更好看
        }

    # 自定义验证逻辑：价格不能小于等于0
    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise forms.ValidationError("Цена должна быть больше нуля! (价格必须大于0)")
        return price