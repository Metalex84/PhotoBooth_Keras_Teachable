from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import base64
from io import BytesIO
from PIL import Image
from predictor import ImagePredictor
from collage import CollageGenerator

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Allowed image extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}

def allowed_file(filename):
    """Check if file has an allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Ensure upload directory exists
os.makedirs('static/uploads', exist_ok=True)
os.makedirs('static/collages', exist_ok=True)

# Initialize predictor and collage generator
try:
    predictor = ImagePredictor()
    collage_gen = CollageGenerator()
except Exception as e:
    print(f"Error initializing application: {e}")
    raise

@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle image prediction from webcam or file upload."""
    try:
        image_file = None
        source = request.form.get('source', 'file')
        
        if source == 'webcam':
            # Handle base64 encoded webcam image
            image_data = request.form.get('image')
            if not image_data:
                return jsonify({'error': 'No image data provided'}), 400
            
            # Remove the data URL prefix if present
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            
            # Decode base64 image
            image_bytes = base64.b64decode(image_data)
            image = Image.open(BytesIO(image_bytes))
            
            # Save the webcam image
            from datetime import datetime
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            image_filename = f'webcam_{timestamp}.jpg'
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
            image.save(image_path)
            
        else:
            # Handle file upload
            if 'file' not in request.files:
                return jsonify({'error': 'No file provided'}), 400
            
            image_file = request.files['file']
            if image_file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            # Validate file extension
            if not allowed_file(image_file.filename):
                return jsonify({'error': 'Invalid file type. Please upload an image file (PNG, JPG, JPEG, GIF, BMP, WEBP)'}), 400
            
            # Save uploaded file
            from datetime import datetime
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            ext = os.path.splitext(image_file.filename)[1].lower()
            image_filename = f'upload_{timestamp}{ext}'
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
            image_file.save(image_path)
        
        # Make prediction
        class_name, confidence, class_index = predictor.predict(image_path)
        
        # Check if it's "Hat and Glasses" (class index 3 based on labels.txt)
        # 0: Natural, 1: Glasses, 2: Hat, 3: Hat and Glasses
        create_collage = (class_name.lower() == "hat and glasses")
        
        collage_path = None
        collage_url = None
        
        if create_collage:
            # Create collage
            collage_path = collage_gen.create_collage(image_path, class_name, confidence)
            # Convert to relative URL
            collage_url = '/' + collage_path.replace('\\', '/')
        
        # Create user-friendly messages based on detection
        if create_collage:
            message = '🎉 Perfect! You have both hat AND glasses! Creating your photo booth collage!'
        else:
            if class_name.lower() == 'natural':
                message = '❌ No hat or glasses detected. Please wear BOTH a hat AND glasses to create a collage!'
            elif class_name.lower() == 'glasses':
                message = '👓 Nice glasses! But we also need a hat to create the collage. Please add a hat!'
            elif class_name.lower() == 'hat':
                message = '🎩 Nice hat! But we also need glasses to create the collage. Please add glasses!'
            else:
                message = f'❌ Detection: {class_name}. We need both hat AND glasses for the collage!'
        
        # Create response
        response = {
            'success': True,
            'class': class_name,
            'confidence': round(confidence * 100, 2),
            'create_collage': create_collage,
            'original_image': '/' + image_path.replace('\\', '/'),
            'collage_url': collage_url,
            'message': message
        }
        
        return jsonify(response)
        
    except FileNotFoundError as e:
        return jsonify({'error': f'File error: {str(e)}'}), 404
    except ValueError as e:
        return jsonify({'error': f'Invalid input: {str(e)}'}), 400
    except Exception as e:
        # Log the error for debugging
        print(f"Error processing image: {e}")
        return jsonify({'error': f'Processing error: {str(e)}'}), 500

@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files."""
    return send_from_directory('static', filename)

if __name__ == '__main__':
    print("🎭 Photo Booth App Starting...")
    print("📸 The app will create collages ONLY when both hat AND glasses are detected!")
    print("🌐 Open your browser at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
