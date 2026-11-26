from django.shortcuts import redirect
from django.urls import path

from academia.urls import (auth_urls, curso_urls, idioma_urls, matricula_urls,
                           profesor_urls)

urlpatterns = [path('', lambda request: redirect('idioma_list'), name='inicio')]
urlpatterns += idioma_urls.urlpatterns
urlpatterns += profesor_urls.urlpatterns
urlpatterns += curso_urls.urlpatterns
urlpatterns += matricula_urls.urlpatterns
urlpatterns += auth_urls.urlpatterns
