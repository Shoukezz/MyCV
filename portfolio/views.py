from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import ContactMessage
import json


def home(request):
    """Главная страница CV сайта"""
    return render(request, 'portfolio/home.html')


def contact(request):
    """Обработка контактной формы"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get('name', '').strip()
            email = data.get('email', '').strip()
            telegram = data.get('telegram', '').strip()
            message_text = data.get('message', '').strip()
            
            if not name or not message_text:
                return JsonResponse({
                    'success': False,
                    'message': 'Name and message are required!'
                })
            
            if not email and not telegram:
                return JsonResponse({
                    'success': False,
                    'message': 'Please provide either email or telegram!'
                })
            
            ContactMessage.objects.create(
                name=name,
                email=email if email else None,
                telegram=telegram if telegram else None,
                message=message_text
            )
            
            return JsonResponse({
                'success': True,
                'message': 'Message sent successfully! I will get back to you soon.'
            })
            
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'message': 'Invalid data format!'
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'message': 'An error occurred. Please try again!'
            })
    
    return JsonResponse({
        'success': False,
        'message': 'Invalid request method!'
    }) 