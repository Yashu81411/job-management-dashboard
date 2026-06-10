from django.http import JsonResponse


def success_response(message="", data=None):

    return JsonResponse({
        "success": True,
        "message": message,
        "data": data
    })


def error_response(message="", errors=None, status=400):

    return JsonResponse({
        "success": False,
        "message": message,
        "errors": errors
    }, status=status)