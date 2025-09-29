import time
import random

import requests
from django.core.management.base import BaseCommand
from online.models import Profile
from concurrent.futures import ThreadPoolExecutor


LOGIN_URL = 'https://talkytimes.com/platform/auth/login'
PROFILE_URL = 'https://talkytimes.com/platform/private/personal-profile'


class ProfileWrapper:
    __slots__ = ('_session', '_profile')

    def __init__(self, profile):
        self._session = None
        self._profile = profile

    def login(self):
        if self._session:
            del self._session
        self._session = requests.session()

        payload = {'email': self._profile.login, 'captcha': '', 'password': self._profile.password}
        response = self._session.post(url=LOGIN_URL, json=payload, timeout=5)

        data = response.json()
        result = data.get('data', {}).get('idUser', None)
        logged_in = result is not None

        self._profile.password_correct = logged_in
        self._profile.online_now = logged_in
        self._profile.save()

        time.sleep(random.randint(1, 3) / 10)

        status = 'SUCCESS' if logged_in else 'FAIL'
        print(f'{self._profile.login} LOGIN: {status}')

        return logged_in

    def available(self):
        return self._profile.password_correct

    def check_profile(self):
        try:
            response = self._session.post(url=PROFILE_URL)
        except Exception as e:
            print(f'{self._profile}: EXCEPTION ({type(e)})')
            return

        logged_in = True
        if response.status_code != 200:
            logged_in = self.login()

        status = 'SUCCESS' if logged_in else 'FAIL'
        print(f'{self._profile.login} PROFILE: {status}')

        return logged_in


def _run():
    try:
        profiles = [ProfileWrapper(profile=profile) for profile in Profile.objects.all()]

        with ThreadPoolExecutor(max_workers=2) as executor:
            executor.map(lambda x: x.login(), profiles)

        profiles = [profile for profile in profiles if profile.available()]



        while True:
            start_time = int(time.time())

            with ThreadPoolExecutor(max_workers=2) as executor:
                executor.map(lambda x: x.check_profile(), profiles)

            profiles = [profile for profile in profiles if profile.available()]
            random.shuffle(profiles)

            end_time = int(time.time())

            # Delta should be calculated here

            time.sleep(30)

    except:
        Profile.objects.filter().update(online_now=False)


class Command(BaseCommand):
    def handle(self, *args, **options):
        try:
            _run()
        except KeyboardInterrupt:
            Profile.objects.filter().update(online_now=False)
