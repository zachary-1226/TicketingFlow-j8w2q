from django.db import models


# Create your models here.
class Movie(models.Model):
    """
    A Short Description about this Modeling
    """

    class Meta:
        verbose_name = '电影'
        verbose_name_plural = '电影'

    name = models.CharField(max_length=100, verbose_name='标题')
    director = models.CharField(max_length=50, verbose_name='导演')
    year = models.IntegerField(verbose_name='上映年份')
    length = models.IntegerField(verbose_name='时长')
    description = models.TextField(verbose_name='剧情简介')
    poster = models.ImageField('海报', upload_to='movie_poster/')

    def __str__(self):
        return self.name


class Cinema(models.Model):
    """
    A Short Description about this Modeling
    """

    class Meta:
        verbose_name = '影院'
        verbose_name_plural = '影院'

    cinema_code = models.IntegerField(primary_key=True, verbose_name='编号')
    name = models.CharField(max_length=50, verbose_name='名称')
    city = models.CharField(max_length=30, default='上海', verbose_name='城市')
    capacity = models.IntegerField(verbose_name='容量')
    phone_number = models.CharField(max_length=20, null=True, verbose_name='联系电话')
    address = models.TextField(verbose_name='地址')
    image = models.ImageField('影院图片', upload_to='cinema_images/', null=True, blank=True)

    def __str__(self):
        return self.name


class ShowTime(models.Model):
    """
    A Short Description about this Modeling
    """

    class Meta:
        verbose_name = '场次'
        verbose_name_plural = '场次'

    # choices between PROTECT, CASCADE, SET_NULL, SET_DEFAULT, SET(), DO_NOTHING
    movie = models.ForeignKey('Movie', on_delete=models.PROTECT, verbose_name='电影')
    cinema = models.ForeignKey('Cinema', on_delete=models.PROTECT, verbose_name='影院')

    start_time = models.DateTimeField(verbose_name='开始时间')
    price = models.IntegerField(verbose_name='价格')
    salable_seats = models.IntegerField(verbose_name='可售座位')
    free_seats = models.IntegerField(verbose_name='空余座位')

    SALE_NOT_STARTED = 1
    SALE_OPEN = 2
    TICKETS_SOLD = 3
    SALE_CLOSED = 4
    MOVIE_PLAYED = 5
    SHOW_CANCELED = 6
    status_choices = (
        (SALE_NOT_STARTED, 'فروش آغاز نشده است'),
        (SALE_OPEN, 'در حال فروش بلیت'),
        (TICKETS_SOLD, 'بلیت ها تمام شد'),
        (SALE_CLOSED, 'فروش بلیت بسته شد'),
        (MOVIE_PLAYED, '电影 پخش شد'),
        (SHOW_CANCELED, '场次 لغو شد'),
    )
    status = models.IntegerField(choices=status_choices, verbose_name='状态')

    def __str__(self):
        return '{} - {} - {}'.format(self.movie, self.cinema, self.start_time)

    def get_price_display(self):
        return '{} 元'.format(self.price)

    def reserve_seats(self, seat_count):
        """
        Reserves Seats for a customer
        :param seat_count: An Integer as the number of seats to be reserved
        :return:
        """
        assert isinstance(seat_count, int) and seat_count > 0, 'تعداد صندلی ها صحیح وارد نشده است'
        assert self.status == ShowTime.SALE_OPEN, 'فروش برای این 场次 فعال نیست'
        assert self.free_seats >= seat_count, 'تعداد صندلی های خالی کافی نیست'
        self.free_seats -= seat_count
        if self.free_seats == 0:
            self.status = ShowTime.TICKETS_SOLD
        self.save()


class Ticket(models.Model):
    """
    Represents one or more tickets, bought by a user in an order
    """

    class Meta:
        verbose_name = 'بلیت'
        verbose_name_plural = 'بلیت'

    showtime = models.ForeignKey('ShowTime', on_delete=models.PROTECT, verbose_name='场次')
    customer = models.ForeignKey('accounts.Profile', on_delete=models.PROTECT, verbose_name='خریدار')
    seat_counter = models.IntegerField(verbose_name='تعداد صندلی')
    order_time = models.DateTimeField(verbose_name='زمان خرید', auto_now_add=True)

    def __str__(self):
        return "{} بلیت به 名称 {} برای 电影 {}".format(self.seat_counter, self.customer, self.showtime.movie)
