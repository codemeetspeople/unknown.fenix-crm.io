from django.core.management.base import BaseCommand
from online.models import Profile


# 'ProfileLogin': 'ProfilePassword'
profiles = {

}

class Command(BaseCommand):
    def handle(self, *args, **options):
        for login, password in profiles.items():
            _ = Profile.objects.create(login=login, password=password)