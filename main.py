import cv2 
import matplotlib.pyplot as plt

def apply_colour_filter(image, filter):
    filtered_image=image.copy()
    if filter=="red":
        filtered_image[:, :, 1]=0
        filtered_image[:, :, 0]=0
    elif filter=="blue":
        filtered_image[:, :, 2]=0
        filtered_image[:, :, 1]=0
    elif filter=="green":
        filtered_image[:, :, 2]=0
        filtered_image[:, :, 0]=0
    elif filter=="yellow":
        filtered_image[:, :, 2]=0    
    elif filter=="increase red":
        filtered_image[:, :, 2]=cv2.add(filtered_image[:, :, 2], 50) 
    return filtered_image 
        
image=cv2.imread('image.jpg')
if image is None:
    print("Error: Could not read the image.")
else:
    filter="original"
    print("Press the following keys to apply the filters:  ")
    print("r: Red Tint") 
    print("b: Blue Tint") 
    print("g: Green Tint") 
    print("i: Increasing Red Intensity")
    print("y: Yellow Tint")
    print("q: Quit")
    
    while True:
        filtered_image=apply_colour_filter(image, filter)
        cv2.imshow("Filtered image", filtered_image)
        key=cv2.waitKey(0) & 0xFF
        if key==ord('r'):
            filter="red"
        elif key==ord('b'):
            filter="blue"
        elif key==ord('g'):
            filter="green" 
        elif key==ord('y'):
            filter="yellow"
        elif key==ord('i'):
            filter="increase red"
        elif key==ord('q'):
            filter="quit..."   
            break
        else:
            print("Invalid key pressed please try again.")
            cv2.destroyAllWindows()  
                                 
            
                
          
            
            