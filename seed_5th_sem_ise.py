import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.hub.models import Course

courses_data = [
    {
        'code': 'HSIS01',
        'name': 'SOFTWARE ENGINEERING AND PROJECT MANAGEMENT',
        'department': 'Information Science and Engineering',
        'semester': 5
    },
    {
        'code': 'S5IS01',
        'name': 'ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING',
        'department': 'Information Science and Engineering',
        'semester': 5
    },
    {
        'code': 'S5ISI02',
        'name': 'DATABASE MANAGEMENT SYSTEM',
        'department': 'Information Science and Engineering',
        'semester': 5
    },
    {
        'code': 'S5ISL01',
        'name': 'DESIGN THINKING AND USER EXPERIENCE LAB',
        'department': 'Information Science and Engineering',
        'semester': 5
    },
    {
        'code': 'HS06',
        'name': 'ENVIRONMENTAL STUDIES',
        'department': 'Information Science and Engineering',
        'semester': 5
    }
]

print("Seeding 5th semester ISE courses...")

for course_data in courses_data:
    course, created = Course.objects.get_or_create(
        code=course_data['code'],
        defaults=course_data
    )
    if created:
        print(f"Created course: {course.code} - {course.name}")
    else:
        print(f"Course already exists: {course.code} - {course.name}")
        # Update existing course
        for key, value in course_data.items():
            setattr(course, key, value)
        course.save()

print(f"\nTotal courses in database: {Course.objects.count()}")
print("5th semester ISE courses:")
for course in Course.objects.filter(semester=5, department__contains='Information Science'):
    print(f"  - {course.code}: {course.name}")
