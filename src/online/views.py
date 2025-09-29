from django.conf import settings
from django.http import HttpResponseRedirect, HttpResponse
from django.views import View
import subprocess


class IndexView(View):
    def get(self, request, *args, **kwargs):
        return HttpResponse(content='zalupa')


class RestartView(View):
    def get(self, request, *args, **kwargs):
        try:
            parameters = ['screen', '-XS', 'online', 'quit']
            _ = subprocess.run(parameters, capture_output=True, text=True, check=True)
        except Exception as exc:
            pass

        try:
            parameters = [
                'screen',
                '-S',
                'online',
                '-d',
                '-m',
                settings.PYTHON_PATH,
                settings.MANAGER_PATH,
                'keep_online'
            ]
            _ = subprocess.run(parameters, capture_output=True, text=True, check=True)
        except Exception as exc:
            pass

        return HttpResponseRedirect('/admin/online/profile/')