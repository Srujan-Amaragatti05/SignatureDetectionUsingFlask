import os
path = os.chdir("S:\\Project\\signatureDetectionFlask\\dataset\\positive")
i = 1
for file in os.listdir(path):
            new_file_name = "p_{}.jpg".format(i)
            os.rename(file,new_file_name)
            i = i +1
