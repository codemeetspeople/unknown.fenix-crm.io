from django.core.management.base import BaseCommand
from online.models import Profile
from concurrent.futures import ThreadPoolExecutor


LOGIN_URL = 'https://talkytimes.com/platform/auth/login'


class Command(BaseCommand):
    def handle(self, *args, **options):
        profiles = Profile.objects.all()

        with ThreadPoolExecutor(max_workers=4) as executor:
            executor.map(lambda x: x.log_in(), profiles)
