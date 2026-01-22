from tf_keras.models import load_model  # TensorFlow is required for Keras to work
from tf_keras.layers import DepthwiseConv2D
from PIL import Image, ImageOps  # Install pillow instead of PIL
import numpy as np
import sys
import os

# Disable scientific notation for clarity
np.set_printoptions(suppress=True)

# Suppress TensorFlow warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

class CustomDepthwiseConv2D(DepthwiseConv2D):
    """Custom DepthwiseConv2D that filters out invalid 'groups' parameter."""
    def __init__(self, *args, **kwargs):
        # Remove 'groups' parameter if present (not valid for DepthwiseConv2D)
        kwargs.pop('groups', None)
        super().__init__(*args, **kwargs)

# Load the model with custom object handling
custom_objects = {'DepthwiseConv2D': CustomDepthwiseConv2D}
model = load_model("keras_model.h5", compile=False, custom_objects=custom_objects)

# Load the labels
class_names = open("labels.txt", "r").readlines()

# Check if image path is provided
if len(sys.argv) < 2:
    print("Usage: python main.py <image_path>")
    print("Example: python main.py my_photo.jpg")
    sys.exit(1)

image_path = sys.argv[1]

# Check if image file exists
if not os.path.exists(image_path):
    print(f"Error: Image file not found: {image_path}")
    sys.exit(1)

# Create the array of the right shape to feed into the keras model
# The 'length' or number of images you can put into the array is
# determined by the first position in the shape tuple, in this case 1
data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

# Load the image from the provided path
try:
    image = Image.open(image_path).convert("RGB")
except Exception as e:
    print(f"Error: Failed to load image: {e}")
    sys.exit(1)

# resizing the image to be at least 224x224 and then cropping from the center
size = (224, 224)
image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

# turn the image into a numpy array
image_array = np.asarray(image)

# Normalize the image
normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

# Load the image into the array
data[0] = normalized_image_array

# Predicts the model
try:
    prediction = model.predict(data)
    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence_score = prediction[0][index]
    
    # Print prediction and confidence score
    print("Class:", class_name[2:], end="")
    print("Confidence Score:", confidence_score)
except Exception as e:
    print(f"Error: Prediction failed: {e}")
    sys.exit(1)
