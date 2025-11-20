from sklearn.neighbors import KNeighborsClassifier
import cv2
import pickle 
import numpy as np
import os
import csv
import time
from datetime import datetime
from win32com.client import Dispatch

def speak(str1):
    speak=Dispatch(("SAPI.SpVoice"))
    speak.Speak(str1)
    
video=cv2.VideoCapture(0)
facedetect=cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
if not os.path.exists('data/'):
    os.makedirs('data/')
    
with open('data/names.pkl','rb') as f:
        LABELS=pickle.load(f)
        
with open('data/faces_data.pkl','rb') as f:
        FACES=pickle.load(f)

        
knn=KNeighborsClassifier(n_neighbors=3)

print("Number of Faces:", len(FACES))
print("Number of Labels:", len(LABELS))

knn.fit(FACES,LABELS)

imgBackground=cv2.imread("background.jpg")       


COL_NAMES=['NAME','VOTE','DATE','TIME']


while True:
    ret, frame=video.read()
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces=facedetect.detectMultiScale(gray,1.3,5)
    for(x,y,w,h) in faces:
        crop_img=frame[y:y+h, x:x+w]
        resized_img=cv2.resize(crop_img,(50,50)).flatten().reshape(1,-1)
        output=knn.predict(resized_img)
        ts=time.time()
        date=datetime.fromtimestamp(ts).strftime("%d-%m-%Y")
        timestamp=datetime.fromtimestamp(ts).strftime("%H:%M-%S")
        exist=os.path.isfile("Votes"+".csv")
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),1)
        cv2.rectangle(frame,(x,y),(x+w,y+h),(50,50,255),2)
        cv2.rectangle(frame,(x,y-40),(x+w,y),(50,50,255),-1)
        cv2.putText(frame,str(output[0]),(x,y-15),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),1)
        cv2.rectangle(frame,(x,y),(x+w,y+h),(50,50,255),1)
        attendance=[output[0],timestamp]
    imgBackground[260:260 + 540, 128:128 + 640] = cv2.resize(frame, (640, 540))


        
    cv2.imshow('frame',imgBackground)
    k=cv2.waitKey(1)
    
    def check_if_exists(value):
        try:
            with open ("votes.csv","r") as csvfile:
                reader=csv.reader(csvfile)
                for row in reader:
                    if row and row[0]== value:
                        return True
                
        except  FileNotFoundError:
            print("FILE NOT FOUND OR UNABLE TO OPEN THE CSV FILE.")
        return False

    voter_exist = check_if_exists(output[0])
    if voter_exist:
        time.sleep(1)
        speak("YOU HAVE ALREADY VOTED")
        speak("THANK YOU")
        break
    if k==ord('1'):
        time.sleep(3)
        speak("YOU VOTE HAS BEEN RECORDED")
        if exist:
            with open("votes" + ".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                attendance=[output[0],"BJP",date,timestamp]
                writer.writerow(attendance)
            csvfile.close()
        else:
            with open("votes" + ".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                writer.writerow(COL_NAMES)
                attendance=[output[0],"BJP",date,timestamp]
                writer.writerow(attendance)
            csvfile.close()
        speak("THANK YOU FOR PARTICIPATING IN ELECTIONS ")
        break
    if k==ord('2'):
        time.sleep(3)
        speak("YOU VOTE HAS BEEN RECORDED")
        if exist:
            with open("votes" + ".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                attendance=[output[0],"CONGRESS",date,timestamp]
                writer.writerow(attendance)
            csvfile.close()
        else:
            with open("votes" + ".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                writer.writerow(COL_NAMES)
                attendance=[output[0],"CONGRESS",date,timestamp]
                writer.writerow(attendance)
            csvfile.close()
        speak("THANK YOU FOR PARTICIPATING IN ELECTIONS ")
        break
    
    if k==ord('3'):
        time.sleep(3)
        speak("YOU VOTE HAS BEEN RECORDED")
        if exist:
            with open("votes" + ".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                attendance=[output[0],"AAP",date,timestamp]
                writer.writerow(attendance)
            csvfile.close()
        else:
            with open("votes" + ".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                writer.writerow(COL_NAMES)
                attendance=[output[0],"AAP",date,timestamp]
                writer.writerow(attendance)
            csvfile.close()
        speak("THANK YOU FOR PARTICIPATING IN ELECTIONS ")
        break
    
    if k==ord('4'):
        time.sleep(3)
        speak("YOU VOTE HAS BEEN RECORDED")
        if exist:
            with open("votes" + ".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                attendance=[output[0],"NOTA",date,timestamp]
                writer.writerow(attendance)
            csvfile.close()
        else:
            with open("votes" + ".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                writer.writerow(COL_NAMES)
                attendance=[output[0],"NOTA",date,timestamp]
                writer.writerow(attendance)
            csvfile.close()
        speak("THANK YOU FOR PARTICIPATING IN ELECTIONS ")
        break
    
video.release()
cv2.destroyAllWindows()    
   