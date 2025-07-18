

from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include("home.urls")),
    path('post/', include("post.urls")),
    path('explore/', include("explore.urls")),
    path('leaderboard/',include('leaderboard.urls')),
    path('profile/',include("userprofile.urls")),
    path('accounts/',include("accounts.urls"))
]
