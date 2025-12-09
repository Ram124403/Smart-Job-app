import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartjob.settings')
django.setup()

from django.contrib.auth.models import User

# Update existing Ram user to be staff and superuser
try:
    user = User.objects.get(username='Ram')
    user.set_password('Ram123')
    user.is_staff = True
    user.is_superuser = True
    user.is_active = True
    user.save()
    print('✅ Ram user updated to staff/superuser!')
    print(f'Username: Ram')
    print(f'Password: Ram123')
    print(f'Is Staff: {user.is_staff}')
    print(f'Is Superuser: {user.is_superuser}')
    print(f'Is Active: {user.is_active}')
except User.DoesNotExist:
    # Create new superuser if doesn't exist
    user = User.objects.create_superuser(
        username='Ram',
        email='ram@smartjob.com',
        password='Ram123'
    )
    print('✅ New Ram superuser created!')
    print(f'Username: Ram')
    print(f'Password: Ram123')
    print(f'Is Staff: {user.is_staff}')
    print(f'Is Superuser: {user.is_superuser}')




