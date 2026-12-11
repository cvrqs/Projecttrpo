from django.db import models
from django.utils import timezone

class Article(models.Model):
    title = models.CharField("Заголовок", max_length=200)
    author = models.CharField("Автор", max_length=100)
    content = models.TextField("Текст публикации")
    created_at = models.DateTimeField("Дата создания", default=timezone.now)
    updated_at = models.DateTimeField("Дата изменения", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"

    def __str__(self):
        return self.title
