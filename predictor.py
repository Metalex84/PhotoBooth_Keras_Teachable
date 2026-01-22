from tf_keras.models import load_model
from tf_keras.layers import DepthwiseConv2D
from PIL import Image, ImageOps
import numpy as np
import os

class CustomDepthwiseConv2D(DepthwiseConv2D):
    """Custom DepthwiseConv2D that filters out invalid 'groups' parameter."""
    def __init__(self, *args, **kwargs):
        # Remove 'groups' parameter if present (not valid for DepthwiseConv2D)
        kwargs.pop('groups', None)
        super().__init__(*args, **kwargs)

class ImagePredictor:
    def __init__(self, model_path="keras_model.h5", labels_path="labels.txt"):
        """Initialize the predictor with model and labels."""
        # Disable scientific notation for clarity
        np.set_printoptions(suppress=True)
        
        # Suppress TensorFlow warnings
        os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
        
        # Validate model file exists
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found: {model_path}")
        
        # Validate labels file exists
        if not os.path.exists(labels_path):
            raise FileNotFoundError(f"Labels file not found: {labels_path}")
        
        # Load the model with custom object handling the 'groups' parameter
        try:
            custom_objects = {'DepthwiseConv2D': CustomDepthwiseConv2D}
            self.model = load_model(model_path, compile=False, custom_objects=custom_objects)
        except Exception as e:
            raise RuntimeError(f"Failed to load model: {e}")
        
        # Load the labels
        try:
            with open(labels_path, "r") as f:
                self.class_names = f.readlines()
            if not self.class_names:
                raise ValueError("Labels file is empty")
        except Exception as e:
            raise RuntimeError(f"Failed to load labels: {e}")
    
    def predict(self, image_path):
        """
        Predict the class of an image.
        
        Args:
            image_path: Path to the image file or PIL Image object
            
        Returns:
            tuple: (class_name, confidence_score, class_index)
            
        Raises:
            FileNotFoundError: If image file not found
            ValueError: If image cannot be processed
        """
        # Load image if path is provided, otherwise use the image object
        try:
            if isinstance(image_path, str):
                if not os.path.exists(image_path):
                    raise FileNotFoundError(f"Image file not found: {image_path}")
                image = Image.open(image_path).convert("RGB")
            else:
                image = image_path.convert("RGB")
        except Exception as e:
            raise ValueError(f"Failed to load image: {e}")
        
        # Create the array of the right shape to feed into the keras model
        data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
        
        # Resize the image to 224x224 and crop from center
        size = (224, 224)
        image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)
        
        # Turn the image into a numpy array
        image_array = np.asarray(image)
        
        # Normalize the image
        normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1
        
        # Load the image into the array
        data[0] = normalized_image_array
        
        # Predict
        prediction = self.model.predict(data, verbose=0)
        index = np.argmax(prediction)
        class_name = self.class_names[index].strip()
        confidence_score = float(prediction[0][index])
        
        # Remove the leading number from class name (e.g., "0 Natural" -> "Natural")
        class_name_clean = class_name.split(" ", 1)[1] if " " in class_name else class_name
        
        return class_name_clean, confidence_score, index
