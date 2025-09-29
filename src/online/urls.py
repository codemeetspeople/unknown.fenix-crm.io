from django.urls import path

from online.views import IndexView, RestartView


urlpatterns = [
    path('', IndexView.as_view()),
    path('restart', RestartView.as_view()),
]