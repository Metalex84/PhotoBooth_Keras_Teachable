from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime

class CollageGenerator:
    def __init__(self, output_dir="static/collages"):
        """Initialize the collage generator."""
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def create_collage(self, image_path, class_name, confidence):
        """
        Create a photo booth style collage with the original image.
        
        Args:
            image_path: Path to the original image
            class_name: Predicted class name
            confidence: Confidence score
            
        Returns:
            str: Path to the generated collage
        """
        # Load the original image
        img = Image.open(image_path)
        
        # Create a new image for the collage (25 copies in a 5x5 grid)
        # Calculate dimensions
        img_width, img_height = img.size
        grid_size = 5
        collage_width = img_width * grid_size
        collage_height = img_height * grid_size + 100  # Extra space for text at bottom
        
        # Create white background
        collage = Image.new('RGB', (collage_width, collage_height), 'white')
        
        # Paste the same image 25 times in a 5x5 grid
        for row in range(grid_size):
            for col in range(grid_size):
                x = col * img_width
                y = row * img_height
                collage.paste(img, (x, y))
        
        # Add text overlay at the bottom
        draw = ImageDraw.Draw(collage)
        
        # Try to use a nice font, fall back to default if not available
        try:
            # Try common font paths
            import platform
            if platform.system() == 'Windows':
                font_path = 'C:\\Windows\\Fonts\\arial.ttf'
            else:
                # Try common Linux/Mac paths
                for path in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                            '/System/Library/Fonts/Helvetica.ttc',
                            '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf']:
                    if os.path.exists(path):
                        font_path = path
                        break
                else:
                    font_path = None
            
            if font_path and os.path.exists(font_path):
                font_large = ImageFont.truetype(font_path, 40)
                font_small = ImageFont.truetype(font_path, 25)
            else:
                raise FileNotFoundError("No system font found")
        except Exception:
            # Fall back to Pillow's default font
            font_large = ImageFont.load_default(size=40)
            font_small = ImageFont.load_default(size=25)
        
        # Add text
        text_y = img_height * grid_size + 10
        text1 = f"🎉 Photo Booth - {class_name.upper()} 🎉"
        text2 = f"Confidence: {confidence:.1%} | {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        # Center the text
        bbox1 = draw.textbbox((0, 0), text1, font=font_large)
        text1_width = bbox1[2] - bbox1[0]
        text1_x = (collage_width - text1_width) // 2
        
        bbox2 = draw.textbbox((0, 0), text2, font=font_small)
        text2_width = bbox2[2] - bbox2[0]
        text2_x = (collage_width - text2_width) // 2
        
        draw.text((text1_x, text_y), text1, fill='black', font=font_large)
        draw.text((text2_x, text_y + 50), text2, fill='gray', font=font_small)
        
        # Save the collage
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        collage_filename = f"collage_{timestamp}.jpg"
        collage_path = os.path.join(self.output_dir, collage_filename)
        collage.save(collage_path, quality=95)
        
        return collage_path
