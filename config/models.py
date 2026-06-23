from django.db import models

class CompanyInfo(models.Model):
    title = models.CharField(max_length=150, verbose_name="Название компании")
    description = models.TextField(verbose_name="Описание")
    logo = models.ImageField(upload_to="company/", verbose_name="Логотип")
    phone = models.CharField(max_length=20, verbose_name="Номер телефона")
    email = models.EmailField(verbose_name="Email")
    address = models.CharField(max_length=255, verbose_name="Адрес")
    social_url = models.URLField(verbose_name="Ссылка на соцсети", blank=True, null=True)

    class Meta:
        verbose_name = "Информация о компании"
        verbose_name_plural = "Информация о компании"

    def __str__(self):
        return self.title

class Service(models.Model): # Услуги (в данном шаблоне — Автомобили)
    title = models.CharField(max_length=150, verbose_name="Название автомобиля")
    description = models.TextField(verbose_name="Характеристики / Описание")
    price = models.IntegerField(verbose_name="Цена (сом / USD)")
    image = models.ImageField(upload_to="services/", verbose_name="Фото автомобиля")

    class Meta:
        verbose_name = "Автомобиль (Услуга)"
        verbose_name_plural = "Автомобили (Услуги)"

    def __str__(self):
        return self.title





























# from django.db import models


# from django.db import models

# class CompanyInfo(models.Model):
#     title = models.CharField(max_length=150, verbose_name="Название компании")
#     description = models.TextField(verbose_name="Описание компании")
#     logo = models.ImageField(upload_to="company/", verbose_name="Логотип")
#     phone = models.CharField(max_length=20, verbose_name="Номер телефона")
#     email = models.EmailField(verbose_name="Email")
#     address = models.CharField(max_length=255, verbose_name="Адрес")
#     social_url = models.URLField(verbose_name="Ссылка на соцсеть", blank=True, null=True)

#     class Meta:
#         verbose_name = "Информация о компании"
#         verbose_name_plural = "Информация о компании"

#     def __str__(self):
#         return self.title


# class Service(models.Model):
#     title = models.CharField(max_length=150, verbose_name="Название услуги")
#     description = models.TextField(verbose_name="Описание услуги")
#     price = models.DecimalField(max_length=10, max_digits=10, decimal_places=2, verbose_name="Цена")
#     image = models.ImageField(upload_to="services/", verbose_name="Изображение услуги")

#     class Meta:
#         verbose_name = "Услуга"
#         verbose_name_plural = "Услуги"

#     def __str__(self):
#         return self.title