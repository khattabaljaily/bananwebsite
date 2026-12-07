from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = 'core'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('services/', views.ServiceListView.as_view(), name='services'),
    path('services/<slug:slug>/', views.ServiceDetailView.as_view(), name='service_detail'),
    path('portfolio/banan-ims/', views.BananIMSProductView.as_view(), name='product_banan_ims'),
    path('portfolio/banan-bcms/', views.BananBCMSProductView.as_view(), name='product_banan_bcms'),
    path('portfolio/wakeel/', views.WakeelProductView.as_view(), name='product_wakeel'),
    path('portfolio/banan-platform/', views.BananPlatformProductView.as_view(), name='product_banan_platform'),
    path('portfolio/banan-store/', views.BananStoreProductView.as_view(), name='product_banan_store'),
    path('portfolio/misfound/', views.MisfoundProductView.as_view(), name='product_misfound'),
    path('portfolio/banan-auto/', views.BananAutoProductView.as_view(), name='product_banan_auto'),
    path('portfolio/banan-touch/', views.BananTouchProductView.as_view(), name='product_banan_touch'),
    path('platforms/', views.PlatformsIndexView.as_view(), name='platforms'),
    # the section used to be called Products: the old address leads to the new one
    path('products/', RedirectView.as_view(pattern_name='core:platforms', permanent=True)),
    # "Our work" was merged into Platforms: the old list address now leads there
    path('portfolio/', RedirectView.as_view(pattern_name='core:platforms', permanent=True), name='portfolio'),
    path('portfolio/<slug:slug>/', views.PortfolioDetailView.as_view(), name='project_detail'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('website-design-request/', views.WebsiteRequestView.as_view(), name='website_request'),
]
