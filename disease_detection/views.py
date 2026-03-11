
# Create your views here.
from django.shortcuts import render
from django.conf import settings
import os
import cv2
import numpy as np
from .models import SkinDiseaseModel
from keras.models import load_model
from .forms import SkinDiseaseForm
from io import BytesIO
# from PIL import Image
#loading all the models
skin_model=load_model(os.path.join(settings.BASE_DIR, 'disease_detection/models/skin_model.h5'))



def process(image_obj):
    # Read the image data from the uploaded image object
    img_data = image_obj.read()
    nparr = np.frombuffer(img_data, np.uint8)

    # Decode the image data using OpenCV
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Resize the image to the desired size
    img = cv2.resize(img, (32, 32))

    # Add an additional dimension to the image for batching (assuming you're using a CNN)
    img = np.expand_dims(img, axis=0)

    return img

def process_200(image_obj):
    # Read the image data from the uploaded image object
    img_data = image_obj.read()
    nparr = np.frombuffer(img_data, np.uint8)

    # Decode the image data using OpenCV
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Resize the image to the desired size
    img = cv2.resize(img, (200, 200))

    # Add an additional dimension to the image for batching (assuming you're using a CNN)
    img = np.expand_dims(img, axis=0)

    return img



def skin_disease(pred_list):
  x=np.argmax(pred_list)
  if x==0:
    output='Acne'
  elif x==1:
    output='Eczema'
  elif x==2:
    output='Psoriasis'
  return output
def skin_disease_model_detection(img):
    pred=skin_model.predict(img)
    output=skin_disease(pred)
    return output


def home(request):
    return render(request, 'home.html')

def about_us(request):
    return render(request, 'about-us.html')

# def info(request):
#     return render(request, 'info.html')
def info(request):
    # Query all disease models to get the data from the database
    skin_disease_data = SkinDiseaseModel.objects.all()
    # Pass the query results to the template context
    return render(request, 'info.html', {
        'skin_disease_data': skin_disease_data,
    })

def detection(request):
    return render(request, 'detection.html')

# Implement similar views for brain_tumor_detect, skin_disease_detect, and kidney_disease_detect
def skin_disease_detect(request):
    if request.method == 'POST':
        form = SkinDiseaseForm(request.POST, request.FILES)
        if form.is_valid():
            # Get the uploaded image
            image = form.cleaned_data['p_image']
            image=process_200(image)
            output=skin_disease_model_detection(image)
            # form.p_disease=output
            # form.save()
            instance = form.save(commit=False)  # Do not save to database yet
            instance.p_disease = output
            instance.save()


            return render(request, 'index.html', {'form': form, 'result': output})

    else:
        form = SkinDiseaseForm()

    return render(request, 'index.html', {'form': form})
