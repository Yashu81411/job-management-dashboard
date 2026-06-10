from datetime import datetime


def validate_job(data):

    errors = {}

    if not data.get("title"):
        errors["title"] = "Title is required"

    if not data.get("status"):
        errors["status"] = "Status is required"

    if not data.get("category"):
        errors["category"] = "Category is required"

    if not data.get("city"):
        errors["city"] = "City is required"

    if not data.get("address"):
        errors["address"] = "Address is required"

    if not data.get("state"):
        errors["state"] = "State is required"

    if not data.get("description"):
        errors["description"] = "Description is required"

    start_date = data.get("start_date")
    end_date = data.get("end_date")

    if not start_date:
        errors["start_date"] = "Start date is required"

    if not end_date:
        errors["end_date"] = "End date is required"

    if start_date and end_date:

        try:
            start = datetime.strptime(start_date, "%Y-%m-%d")
            end = datetime.strptime(end_date, "%Y-%m-%d")

            if start >= end:
                errors["date"] = "Start date must be less than end date"

        except ValueError:
            errors["date"] = "Invalid date format. Use YYYY-MM-DD"

    return errors