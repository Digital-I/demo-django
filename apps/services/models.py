from django.db import models


class Service(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = 'service'
        verbose_name_plural = 'services'

    def __str__(self):
        return self.title
