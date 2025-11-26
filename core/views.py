import json
from datetime import date, datetime
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Task

def index(request):
    return render(request, 'index.html')

@csrf_exempt
def analyze_tasks(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        tasks = data.get('tasks', [])
        strategy = data.get('strategy', 'smart_balance')
        
        if not tasks:
            db_tasks = Task.objects.all()
            for t in db_tasks:
                tasks.append({
                    'id': t.id,
                    'title': t.title,
                    'due_date': t.due_date.strftime('%Y-%m-%d'),
                    'estimated_hours': t.estimated_hours,
                    'importance': t.importance,
                    'dependencies': t.dependencies
                })

        processed_tasks = []
        today = date.today()

        for task in tasks:
            due_str = task.get('due_date')
            if due_str:
                try:
                    due_date = datetime.strptime(due_str, '%Y-%m-%d').date()
                except:
                    due_date = today
            else:
                due_date = today

            days_left = (due_date - today).days
            hours = float(task.get('estimated_hours', 0))
            importance = int(task.get('importance', 0))
            
            score = 0
            reason = ""

            if strategy == 'fastest_wins':
                score = (10 / (hours + 1)) * 10
                reason = "Based on effort"
            
            elif strategy == 'high_impact':
                score = importance * 10
                reason = "Based on importance"
            
            elif strategy == 'deadline_driven':
                score = 100 - days_left
                reason = "Based on deadline"
            
            else:
                score = importance * 5
                if days_left < 3:
                    score += 30
                if hours < 3:
                    score += 20
                reason = "Balanced score"

            task['priority_score'] = round(score, 1)
            task['explanation'] = reason
            processed_tasks.append(task)

        processed_tasks.sort(key=lambda x: x['priority_score'], reverse=True)
        
        return JsonResponse({'tasks': processed_tasks, 'status': 'success'})
    
    return JsonResponse({'status': 'error'})

def suggest_tasks(request):
    tasks = list(Task.objects.values())
    return JsonResponse({'suggestions': tasks[:3]})
