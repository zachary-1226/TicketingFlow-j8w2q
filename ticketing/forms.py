from django import forms

from ticketing.models import Cinema


class ShowTimeSearchForm(forms.Form):
    movie_name = forms.CharField(max_length=100, label='名称 电影', required=False,
                                 widget=forms.TextInput(attrs={'class': 'something'}))
    sale_is_open = forms.BooleanField(label='فقط 场次 های قابل فروش', required=False)
    movie_length_min = forms.IntegerField(label='حداقل زمان 电影', min_value=0, max_value=200, required=False)
    movie_length_max = forms.IntegerField(label='حداکثر زمان 电影', min_value=0, max_value=200, required=False)

    PRICE_ANY = '0'
    PRICE_UNDER_10 = '1'
    PRICE_10_TO_15 = '2'
    PRICE_15_TO_20 = '3'
    PRICE_ABOVE_20 = '4'
    PRICE_LEVEL_CHOICES = (
        (PRICE_ANY, 'هر 价格ی'),
        (PRICE_UNDER_10, 'تا 10 هزار 元'),
        (PRICE_10_TO_15, '10 تا 15 هزار 元'),
        (PRICE_15_TO_20, '15 تا 20 هزار 元'),
        (PRICE_ABOVE_20, 'بیش از 20 هزار 元'),
    )
    price_level = forms.ChoiceField(label='محدوده 价格', choices=PRICE_LEVEL_CHOICES, required=False)

    cinema = forms.ModelChoiceField(label='影院', queryset=Cinema.objects.all(), required=False)

    def get_price_boundaries(self):
        price_level = self.cleaned_data['price_level']
        if price_level == ShowTimeSearchForm.PRICE_UNDER_10:
            return None, 10000
        elif price_level == ShowTimeSearchForm.PRICE_10_TO_15:
            return 10000, 15000
        elif price_level == ShowTimeSearchForm.PRICE_15_TO_20:
            return 15000, 20000
        elif price_level == ShowTimeSearchForm.PRICE_ABOVE_20:
            return 20000, None
        else:
            return None, None
