from django.shortcuts import render, redirect
from .etl import run_etl  # We'll create this next

def upload_and_run(request):
    if request.method == "POST":
        file = request.FILES['csvfile']

        # Save uploaded CSV
        with open("students.csv", "wb+") as f:
            for chunk in file.chunks():
                f.write(chunk)

        # Run ETL process
        run_etl()

        return redirect("success")  # We'll create a success page next

    return render(request, "upload.html")