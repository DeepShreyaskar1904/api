from django.shortcuts import render
from django.http import JsonResponse
#
# def api(req):
#     return JsonResponse({
#         'data':{
#             'Name':'Deep Shreyaskar',
#             'Profession':'Singer,Guitarist,Musician',
#             'Age':21
#         }
#     })
# # Create your views here.

import json
import joblib
import os
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

model = joblib.load(MODEL_PATH)

@csrf_exempt
def api(request):

    # 👉 GET request handle
    if request.method == "GET":
        return JsonResponse({
            "message": "ML API is running. Use POST request with study_hours."
        })

    # 👉 POST request handle
    if request.method == "POST":
        data = json.loads(request.body)
        hours = data.get("study_hours")

        prediction = model.predict([[hours]])

        return JsonResponse({
            "study_hours": hours,
            "predicted_marks": float(prediction[0])
        })

    # 👉 safety fallback
    return JsonResponse({"error": "Invalid request method"}, status=400)


def home(request):
    return render(request, "frontend.html")
