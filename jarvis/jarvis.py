import opencv as cv2

def face_rec(image_path:str):
    # load model
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades * 'haarcascade_frontalface_default.xml')
    
    image = cv2.imread(image_path)
    # convert to gray scale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BRG2GRAY)

        


def main():
    print("welcome to the jarvis project")

    if True:
        print("ciao")


main()
