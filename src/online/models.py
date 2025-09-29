from django.db import models
from django.utils.translation import gettext as _
from concurrent.futures import ThreadPoolExecutor

import requests


LOGIN_URL = 'https://talkytimes.com/platform/auth/login'
PROFILE_URL = 'https://talkytimes.com/platform/private/personal-profile'


class Profile(models.Model):
    class Meta:
        verbose_name = _('Профиль')
        verbose_name_plural = _('Профили')

    login = models.CharField(max_length=60, null=False, blank=False, unique=True, verbose_name=_('Логин'))
    password = models.CharField(max_length=60, null=False, blank=False, verbose_name=_('Пароль'))
    password_correct = models.BooleanField(default=True, verbose_name=_('Пароль корректный'))
    online_now = models.BooleanField(default=False, verbose_name=_('В онлайне'))

    def log_in(self):
        payload = {'email': self.login, 'captcha': '', 'password': self.password}
        response = requests.post(url=LOGIN_URL, json=payload, timeout=5)
        data = response.json()

        result = data.get('data', {}).get('idUser', None)

        self.password_correct = result is not None
        self.save()

        return result is not None

    def __str__(self):
        return self.login
