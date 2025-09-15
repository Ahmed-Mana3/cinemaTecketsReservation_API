"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from tickets import views
from rest_framework.routers import DefaultRouter
# create token for the user when you use this view -->     path('api-token-auth/', obtain_auth_token),
from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register('guests', views.viewsets_guest)
router.register('movies', views.viewsets_movie)
router.register('reservations', views.viewsets_reservation)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    # 1
    path('django/no_rest_no_model', views.no_rest_no_model),
    # 2
    path('django/no_rest_from_model', views.no_rest_from_model),
    # 3.1
    path('rest/FBV_list', views.FBV_list),
    # 3.2
    path('rest/FBV_pk/<int:pk>', views.FBV_pk),
    #4.1
    path('rest/CBV_list', views.CBV_list.as_view()),
    #4.2
    path('rest/CBV_pk/<int:pk>', views.CBV_pk.as_view()),
    #5.1
    path('rest/mixins_list', views.mixins_list.as_view()),
    #5.2
    path('rest/mixins_pk/<int:pk>', views.mixins_pk.as_view()),
    #6.1
    path('rest/generics_list', views.generics_list.as_view()),
    #6.2
    path('rest/generics_pk/<int:pk>', views.generics_pk.as_view()),
    # 7
    path('rest/viewsets/', include(router.urls)),
    # working on reservations and movies
    path('rest/find_movie/', views.find_movie),
    path('rest/new_reservation/', views.new_reservation),

    # --> token authentication creation
    path('api-token-auth/', obtain_auth_token),
    # 10
    path('rest/Post_pk/<int:pk>', views.Post_pk.as_view()),
]
