import numpy as np
import cv2
# from sklearn.decomposition import PCA
import pickle

saved_model=pickle.load(open("./.ipynb_checkpoints/my_model.pkl", "rb"))
status = True

pca=pickle.load(open("E:/College/Project/signatureDetectionFlask/.ipynb_checkpoints/pca_model", "rb"))

def check(input_img):
    print(" your image is : " + input_img)
    print(input_img)

    # B=[]
    # img=cv2.imread('/images/'+input_img,0)
    # img1=cv2.resize(img,(200,200))
    # img1=img1.reshape(1,-1)/255

    # B.append(img1)
    # B=np.array(B)
    # B_updated=B.reshape(len(B),-1)
    # print(B.shape,B_updated.shape)

    # pca=PCA(.98)
    # pca_test=pca.transform(B_updated)

    # output=saved_model.predict(B_updated)
    # print(output)
    # if output[0][0] == 1:
    #     status = True
    # else:
    #     status = False

    B=[]
    img=cv2.imread('images/'+input_img,0)
    img1=cv2.resize(img,(200,200))
    img1=img1.reshape(1,-1)/255
    B.append(img1)
    B=np.array(B)
    # prediction=new_model.predict(B)
    # print(B.shape)
    B_updated=B.reshape(len(B),-1)
    print(B.shape,B_updated.shape)

    pca_test=pca.transform(B_updated)

    output=saved_model.predict(B_updated)
    # pre_class=dec[pred[1]]
    # print(pre_class)

    print(output)
    if output == 1:
        status = True
    else:
        status = False

    print(status)
    return status