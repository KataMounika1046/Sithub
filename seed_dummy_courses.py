import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.hub.models import Course, Branch

# Minimal, representative dummy courses for each branch and a couple of semesters
DUMMY: dict[str, list[dict]] = {
    'cse': [
        {'code': 'CSE301', 'name': 'Data Structures and Algorithms', 'semester': 3},
        {'code': 'CSE501', 'name': 'Operating Systems', 'semester': 5},
    ],
    'aiml': [
        {'code': 'AIML301', 'name': 'AI Principles', 'semester': 3},
        {'code': 'AIML501', 'name': 'Machine Learning Fundamentals', 'semester': 5},
    ],
    'aids': [
        {'code': 'AIDS301', 'name': 'Data Science Fundamentals', 'semester': 3},
        {'code': 'AIDS501', 'name': 'Big Data Analytics', 'semester': 5},
    ],
    'ece': [
        {'code': 'ECE301', 'name': 'Digital Electronics', 'semester': 3},
        {'code': 'ECE501', 'name': 'Signals and Systems', 'semester': 5},
    ],
    'eee': [
        {'code': 'EEE301', 'name': 'Circuits and Networks', 'semester': 3},
        {'code': 'EEE501', 'name': 'Power Systems', 'semester': 5},
    ],
    'ei': [
        {'code': 'EI301', 'name': 'Measurements and Instrumentation', 'semester': 3},
        {'code': 'EI501', 'name': 'Control Systems', 'semester': 5},
    ],
    'et': [
        {'code': 'ET301', 'name': 'Communication Theory', 'semester': 3},
        {'code': 'ET501', 'name': 'Microwave Engineering', 'semester': 5},
    ],
    'mech': [
        {'code': 'MECH301', 'name': 'Thermodynamics', 'semester': 3},
        {'code': 'MECH501', 'name': 'Machine Design', 'semester': 5},
    ],
    'civil': [
        {'code': 'CIVIL301', 'name': 'Surveying', 'semester': 3},
        {'code': 'CIVIL501', 'name': 'Structural Analysis', 'semester': 5},
    ],
    'biotech': [
        {'code': 'BT301', 'name': 'Cell Biology', 'semester': 3},
        {'code': 'BT501', 'name': 'Genetic Engineering', 'semester': 5},
    ],
    # ISE already seeded for sem 5; add a couple of general ones to demonstrate
    'ise': [
        {'code': 'ISE301', 'name': 'Database Systems Basics', 'semester': 3},
    ],
}

print('Seeding dummy courses for all branches...')
created_count = 0
updated_count = 0

for branch_value, courses in DUMMY.items():
    for c in courses:
        defaults = {
            'name': c['name'],
            'branch': branch_value,
            'semester': c['semester'],
        }
        obj, created = Course.objects.get_or_create(code=c['code'], defaults=defaults)
        if created:
            created_count += 1
            print(f"Created: {obj.code} - {obj.name} [{obj.branch.upper()} Sem {obj.semester}]")
        else:
            # keep code stable, update other fields to latest defaults
            obj.name = defaults['name']
            obj.branch = defaults['branch']
            obj.semester = defaults['semester']
            obj.save()
            updated_count += 1
            print(f"Updated: {obj.code} - {obj.name} [{obj.branch.upper()} Sem {obj.semester}]")

print(f"\nDone. Created {created_count}, Updated {updated_count}.")

# Summary by branch
from collections import defaultdict
counts = defaultdict(int)
for b, _ in DUMMY.items():
    counts[b] = Course.objects.filter(branch=b).count()

print('\nCourses per branch:')
for choice in Branch.choices:
    b = choice[0]
    print(f" - {choice[1]}: {counts.get(b, 0)}")
