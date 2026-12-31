import json
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
from accounts.models import User


@csrf_exempt
def user_register(request):

    if request.method != "POST":
        return JsonResponse({
            "success": False,
            "message": "Method not allowed."
        }, status=405)

    data = json.loads(request.body)

    first_name = data.get("first_name")
    last_name = data.get("last_name")
    username = data.get("username")
    password = data.get("password")

    user = User.objects.filter(username=username)

    if user.exists():
        return JsonResponse({
            "success": False,
            "message": "Username already exists.",
        })
    
    user = User.objects.create(
      first_name=first_name,  
      last_name=last_name,
      username=username
    )

    user.set_password(password)
    user.save()
    
    return JsonResponse({
        "success": True,
        "message": "Account created successfully.",
        "data":{
            "id": user.id,
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name
        }
    })


