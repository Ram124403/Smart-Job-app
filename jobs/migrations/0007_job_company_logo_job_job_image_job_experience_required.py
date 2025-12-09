# Generated migration for Job model enhancements

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('jobs', '0006_alter_job_job_type_alter_job_requirements_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='job',
            name='company_logo',
            field=models.ImageField(blank=True, help_text='Company logo image', null=True, upload_to='company_logos/'),
        ),
        migrations.AddField(
            model_name='job',
            name='job_image',
            field=models.ImageField(blank=True, help_text='Job banner/carousel image', null=True, upload_to='job_images/'),
        ),
        migrations.AddField(
            model_name='job',
            name='experience_required',
            field=models.CharField(blank=True, help_text='e.g., 2-3 years, Fresher, 5+ years', max_length=100, null=True),
        ),
    ]
