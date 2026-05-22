from pathlib import Path
import pydicom
from pydicom import dcmread
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg') 
import numpy as np

file = Path('/mnt/c/Users/p_h_m/OneDrive/Documents/Clinical Scientist Documentation/Year 1/OneFile Evidence Year 1/INIR/dicom_images/dicom_images/DICOM/00003E3C/AA828090/AA7BF4B4/000074CD/EEF7FF9A')
read_dicom = dcmread(file)
image_array = read_dicom.pixel_array

plt.imshow(image_array, cmap=plt.cm.gray)
plt.axis('off')
#plt.show()

patient_id = read_dicom.PatientID
modality = read_dicom.Modality
study_date = read_dicom.StudyDate

#print
print(patient_id, modality, study_date)