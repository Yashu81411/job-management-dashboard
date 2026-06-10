import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Job
from .validators import validate_job
from .utils import success_response, error_response



@csrf_exempt
def create_job(request):

    if request.method != "POST":

        return error_response("Method not allowed", status=405)


    data = request.POST
    image = request.FILES.get("profile_picture")
    # data = json.loads(request.body)
    # print(data) 

    errors = validate_job(data)

    if errors:

        return error_response("Validation failed", errors, status=400)

    job = Job.objects.create(
        title=data["title"],
        status=json.loads(data["status"]),
        category=json.loads(data["category"]),
        address=data["address"],
        city=data["city"],
        state=data["state"],
        start_date=data["start_date"],
        end_date=data["end_date"],
        description=data["description"],
        profile_picture=image
    )

    return success_response(
        "Job created successfully",
        {"id": job.id}
    )


@csrf_exempt
def duplicate_job(request, job_id):

    try:
        job = Job.objects.get(id=job_id)

    except Job.DoesNotExist:

        return error_response(
            "Job not found",
            status=404
        )
        

    if request.method != "POST":
        return error_response("Method not allowed", status=405)

    duplicate = Job.objects.create(
        title=f"{job.title} Copy",
        status=job.status,
        category=job.category,
        address=job.address,
        city=job.city,
        state=job.state,
        start_date=job.start_date,
        end_date=job.end_date,
        description=job.description,
        profile_picture=job.profile_picture
    )

    return success_response(
        "Job duplicated successfully",
        {"id": duplicate.id}
    )

# def get_jobs(request):

#     jobs = Job.objects.all().values()

#     return JsonResponse({
#         "success": True,
#         "data": list(jobs)
#     })

def get_jobs(request):

    jobs = Job.objects.all().order_by('-created_at')

    search = request.GET.get("search")
    status = request.GET.get("status")

    if search:
        jobs = jobs.filter(
            title__icontains=search
        )

    if status:
        jobs = jobs.filter(
            status__contains=[status]
        )

    data = []

    for job in jobs:

        data.append({
            "id": job.id,
            "title": job.title,
            "status": job.status,
            "category": job.category,
            "address": job.address,
            "city": job.city,
            "state": job.state,
            "start_date": str(job.start_date),
            "end_date": str(job.end_date),
            "description": job.description,
            "profile_picture":
                job.profile_picture.url
                if job.profile_picture
                else None,
        })

    return JsonResponse({
        "success": True,
        "count": len(data),
        "data": data
    })


def get_job(request, job_id):

    try:
        job = Job.objects.get(id=job_id)

    except Job.DoesNotExist:

        return error_response("Job not found", status=404)

    return JsonResponse({
        "success": True,
        "data": {
            "id": job.id,
            "title": job.title,
            "status": job.status,
            "category": job.category,
            "address": job.address,
            "city": job.city,
            "state": job.state,
            "start_date": str(job.start_date),
            "end_date": str(job.end_date),
            "description": job.description,
            "profile_picture":
                job.profile_picture.url
                if job.profile_picture
                else None
        }
    })



@csrf_exempt
def update_job(request, job_id):

    print("UPDATE API HIT")
    print("METHOD:", request.method)

    if request.method != "POST":

        return error_response("Method not allowed", status=405)


    try:
        job = Job.objects.get(id=job_id)

    except Job.DoesNotExist:

        return error_response("Job not found", status=404)

    data = request.POST
    image = request.FILES.get("profile_picture")
    # data = json.loads(request.body)


    errors = validate_job(data)

    if errors:

        return error_response("Validation failed", errors, status=400)

    job.title = data["title"]
    job.status = json.loads(data["status"])
    job.category = json.loads(data["category"])
    job.address = data["address"]
    job.city = data["city"]
    job.state = data["state"]
    job.start_date = data["start_date"]
    job.end_date = data["end_date"]
    job.description = data["description"]
    if image:
        job.profile_picture = image

    job.save()

    return success_response("Job updated successfully")


@csrf_exempt
def delete_job(request, job_id):

    if request.method != "DELETE":

        return error_response("Method not allowed", status=405)


    try:
        job = Job.objects.get(id=job_id)

    except Job.DoesNotExist:

        return error_response("Job not found", status=404)

    job.delete()

    return success_response("Job deleted successfully")


def analytics(request):

    jobs = Job.objects.all()

    status_count = {}
    city_count = {}
    state_count = {}

    for job in jobs:

        # status
        for status in job.status:

            status_count[status] = (
                status_count.get(status, 0) + 1
            )

        # city
        city_count[job.city] = (
            city_count.get(job.city, 0) + 1
        )

        # state
        state_count[job.state] = (
            state_count.get(job.state, 0) + 1
        )

    return JsonResponse({
        "success": True,
        "status_distribution": status_count,
        "city_distribution": city_count,
        "state_distribution": state_count
    })