from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

from core.views import set_language_redirect

urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),
    path('set-language/<str:lang_code>/', set_language_redirect, name='set_language_redirect'),
    # BanoKids (Android app): landing page and privacy policy, one stable URL for Google Play (both languages inside).
    path('banokids/', TemplateView.as_view(template_name='banokids/index.html'), name='banokids'),
    path('banokids/privacy/', TemplateView.as_view(template_name='banokids/privacy.html'), name='banokids_privacy'),
    # One More Turn (Android game): privacy policy for Google Play, one stable URL (both languages inside).
    path('onemoreturn/privacy/', TemplateView.as_view(template_name='onemoreturn/privacy.html'), name='onemoreturn_privacy'),
    # Escape 60 (Android game): privacy policy for Google Play, one stable URL (both languages inside).
    path('escape60/privacy/', TemplateView.as_view(template_name='escape60/privacy.html'), name='escape60_privacy'),
    # Mohla (Android game): privacy policy for Google Play, one stable URL (all languages inside).
    path('mohla/privacy/', TemplateView.as_view(template_name='mohla/privacy.html'), name='mohla_privacy'),
]

urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
    path('', include('core.urls', namespace='core')),
    prefix_default_language=True,
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
