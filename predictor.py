import numpy as np
import tensorflow as tf
import pickle
import os
from PIL import Image

with open("./model/final_model.pkl", "rb") as f:
    saved_model = pickle.load(f)


def check(input_img):

    print("your image is:", input_img)

    img_path = os.path.join("images", input_img)

    # Open image
    img = Image.open(img_path)

    # Convert to grayscale
    img = img.convert("L")

    # Resize to 200x200
    img = img.resize((200, 200))

    # Convert to numpy array
    img = np.array(img)

    print("Image Shape:", img.shape)

    # Normalize (optional but recommended)
    img = img / 255.0

    # Flatten image
    img = img.flatten()

    print("Flatten Shape:", img.shape)

    # Reshape for SVM
    img = img.reshape(1, -1)

    print("Final Shape:", img.shape)

    # Prediction
    output = saved_model.predict(img)

    print("Prediction:", output)

    if output[0] == 1:
        return True
    else:
        return False