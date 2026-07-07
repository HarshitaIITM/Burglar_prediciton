import cv2
#Here camera is locked by python program
cap = cv2.VideoCapture(0) #open camera,0 -> use default webcam
# cap = cv2.VideoCapture("video.mp4") #use it if we have video
#1.Capture frames from video or camera feed
#2.Find the differnce between two adjasent frames
#3.If the differnce is big, flag the event and record the frame, else ignore


frames = [] #stores grayscale frames
gap =5 #compare current frame with the frame 5 frames earlier
count =0 #count processed frame

while True: #continue read froms from webcam
    ret, frame = cap.read() #ret->return true if frame succesfully caputerd,or false if camera fails
    #frame ->Actual image from webcam

    #if camera stops providing frames exit loop
    if not ret:
        break

    #convert to grayscale -bcz motion detection only needs brightness information(grayscale is faster and uses less memory)
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    frames.append(gray) #add gray scale image to list

    #keep only required frames ex:[f1,f2,f3,f4,f5,f6,f7] f1 will pop
    if len(frames) > gap+1:
        frames.pop(0) #pop() removes last item ,pop(0) removes first item
    
    #Display frame count
    cv2.putText(frame, f"Frame Count: {count}",(10,30),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

    #Wait until enough frames exist,need atleast 6 frames as gap=5
    if len(frames)>gap:
        diff = cv2.absdiff(frames[0],frames[-1]) #compute differnce pixel wise(large differnce indiactes motion)
        _, thresh = cv2.threshold(diff,30,255,cv2.THRESH_BINARY) #if plixel>30 then pixel=255 else pixel=0 (only significant changes remain)
        contours,_ = cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE) #find connected white blobs(if a person moves white region becomes a contour)

        #Draw bounding boxes
        for c in contours: #loop through all deteced regions
            if cv2.contourArea(c)<500: #ignore small noise
                continue
            x,y,w,h =cv2.boundingRect(c) #get rectangle (x-left,y-top,u-width,h-height)
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2) #draw green box around moving object

        motion = any(cv2.contourArea(c)>5000 for c in contours) #check if motion exist
        #5000 for less sensitive ,250 for more sensitivty

        # If motion detected
        if motion:
            cv2.putText(frame,"Motion Detected!",(10,60),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2) # Display message
            cv2.imwrite(f"Motion_frame_{count}.jpg",frame) #save frame
            print(f"Saved:motion_frame_{count}.jpg") #print message in termial
        cv2.imshow("Motion Detection",frame) #show window-display webcam feed
        count+=1

    # waitkey(1)->Pauses the program for 1 ms & check is a key was pressed on the keyborad during that time
    if cv2.waitKey(1) & 0xFF ==27: #27 is ASCII code for ESC key waitKey(1)->   press ESC to stop
        break   
            
#example:"I am done using the camera.You can free it now"
cap.release() #releases webcam
cv2.destroyAllWindows() #close windows 
        