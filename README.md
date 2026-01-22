# 🎭 Photo Booth - Hat & Glasses Detector

A fun web application that uses machine learning to detect whether you're wearing a hat and glasses, and creates a photo booth collage when both are detected!

## 🌟 Features

- 📷 **Webcam Support**: Take photos directly from your camera
- 📁 **File Upload**: Upload existing photos
- 🤖 **ML Detection**: Uses TensorFlow/Keras to detect:
  - Natural (no accessories)
  - Glasses only
  - Hat only
  - Hat AND Glasses (triggers collage creation!)
- 🎨 **Collage Generation**: Creates a 5x5 photo booth collage when both hat and glasses are detected
- 💬 **Smart Feedback**: Clear visual and text feedback based on what's detected
- 📱 **Responsive Design**: Works on desktop and mobile devices

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Webcam (optional, for live capture)

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd Teachable
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

#### Web Application

```bash
python app.py
```

Then open your browser to: **http://localhost:5000**

#### Command Line Tool

To predict a single image:

```bash
python main.py path/to/your/image.jpg
```

## 📖 Usage

### Web Interface

1. **Start the app**: Run `python app.py`
2. **Choose your input method**:
   - **Webcam**: Click "Start Webcam" → Position yourself → "Capture Photo"
   - **Upload**: Drag & drop or click to select a photo
3. **Get results**: The app will show:
   - What it detected
   - Confidence level
   - A collage (if you have both hat AND glasses!)
   - Helpful hints if something's missing

### Command Line

```bash
python main.py my_photo.jpg
```

Output:
```
Class: Hat and Glasses
Confidence Score: 0.9823
```

## 📁 Project Structure

```
Teachable/
├── app.py                 # Flask web application
├── predictor.py           # ML model inference
├── collage.py            # Collage generation
├── main.py               # CLI tool
├── keras_model.h5        # Pre-trained model
├── labels.txt            # Class labels
├── requirements.txt      # Dependencies
├── templates/
│   └── index.html        # Web UI
└── static/
    ├── uploads/          # Uploaded images
    └── collages/         # Generated collages
```

## 🛠️ Technical Details

### Dependencies

- **TensorFlow 2.20+**: Machine learning framework
- **tf-keras 2.20+**: Keras 2.x compatibility layer
- **Flask 3.0+**: Web framework
- **Pillow 10.0+**: Image processing
- **NumPy 1.24+**: Numerical operations

### Model

The model is trained using [Teachable Machine](https://teachablemachine.withgoogle.com/) and detects four classes:
- 0: Natural (no hat or glasses)
- 1: Glasses only
- 2: Hat only
- 3: Hat and Glasses

Input: 224x224 RGB images  
Output: Probability distribution across 4 classes

## 🎨 Customization

### Changing Classes

To use your own model:
1. Train a model on [Teachable Machine](https://teachablemachine.withgoogle.com/)
2. Download as "TensorFlow > Keras"
3. Replace `keras_model.h5` and `labels.txt`
4. Update the collage trigger condition in `app.py` (line 75)

### Styling

Edit `templates/index.html` to customize:
- Colors (CSS section)
- Layout
- Messages
- Button styles

### Collage Format

Modify `collage.py` to change:
- Grid size (currently 5x5)
- Font styles
- Text placement
- Image quality

## 🐛 Troubleshooting

### Model loading fails
- Ensure `keras_model.h5` and `labels.txt` are in the project root
- Check that tf-keras is installed: `pip install tf-keras`

### Webcam not working
- Grant camera permissions in your browser
- Try the file upload option instead
- Check browser console for errors

### Collage text is small/basic
- Install system fonts (Arial on Windows is recommended)
- The app will fall back to basic fonts if system fonts aren't found

### "No module named 'flask'" error
- Activate your virtual environment first
- Run `pip install -r requirements.txt`

## 📊 Known Limitations

- Model accuracy depends on lighting and camera quality
- Best results with clear, front-facing photos
- Accessories should be clearly visible
- File uploads limited to 16MB

## 🔒 Security Notes

For production deployment:
- Set `debug=False` in app.py
- Use a production WSGI server (gunicorn, uWSGI)
- Add CSRF protection
- Implement rate limiting
- Use HTTPS
- Set up proper logging and monitoring

## 📄 License

This project uses a model trained with Google's Teachable Machine. Please review Teachable Machine's terms of service for model usage.

## 🤝 Contributing

Suggestions and improvements welcome! Feel free to:
- Report bugs
- Suggest features
- Improve documentation
- Submit pull requests

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review `PROJECT_STATUS.md` for detailed technical information
3. Check that all dependencies are correctly installed

---

**Made with ❤️ using TensorFlow and Teachable Machine**

Happy photo booth-ing! 📸✨
