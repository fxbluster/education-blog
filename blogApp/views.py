from django.http import HttpResponse
from django.shortcuts import render


def app_status(request):
    return HttpResponse("Education blog is running", content_type="text/plain")


def home(request):
    return render(request, 'blogApp/home.html')


def courses(request):
    course_list = [
        {
            'title': 'Python Fundamentals',
            'level': 'Beginner',
            'level_class': 'beginner',
            'duration': '4 weeks',
            'description': 'Variables, loops, functions, and basic problem solving with small console programs.',
        },
        {
            'title': 'HTML & CSS Layout Basics',
            'level': 'Beginner',
            'level_class': 'beginner',
            'duration': '3 weeks',
            'description': 'Building clean pages with semantic tags, flexbox, and simple grid layouts.',
        },
        {
            'title': 'Django Web Starter',
            'level': 'Intermediate',
            'level_class': 'intermediate',
            'duration': '5 weeks',
            'description': 'Project structure, views, URL routing, templates, and serving static files.',
        },
    ]
    return render(request, 'blogApp/courses.html', {'courses': course_list})


def study_tips(request):
    tip_groups = [
        {
            'group_name': 'Planning & Time Management',
            'tips': [
                {
                    'title': 'Study in short blocks',
                    'text': 'Work for 35-40 minutes without your phone, then take a 5-10 minute break before the next round.',
                },
                {
                    'title': 'Write down daily goals',
                    'text': 'Pick two or three small topics for each day instead of trying to finish an entire chapter at once.',
                },
            ],
        },
        {
            'group_name': 'Practice & Recall',
            'tips': [
                {
                    'title': 'Type the code yourself',
                    'text': 'Do not just read examples. Rewrite them in your editor, break something small, and fix it.',
                },
                {
                    'title': 'Explain it in simple words',
                    'text': 'After learning a concept, write two sentences about how it works as if explaining it to a classmate.',
                },
            ],
        },
    ]
    return render(request, 'blogApp/study_tips.html', {'tip_groups': tip_groups})
