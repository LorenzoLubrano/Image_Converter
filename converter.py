import os
from PIL import Image
import pillow_heif

pillow_heif.register_heif_opener()

SUPPORTED_FORMATS = ['JPEG', 'PNG', 'WEBP', 'AVIF', 'BMP', 'TIFF', 'GIF']

def convert_image(input_path, output_dir, target_format, quality=100):
    """
    Converts an image to the target format and saves it to output_dir.
    quality: int (1-100), used only for JPEG and WEBP.
    Returns the output path if successful, raises Exception otherwise.
    """
    try:
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"File not found: {input_path}")
            
        filename = os.path.basename(input_path)
        name, orig_ext = os.path.splitext(filename)
        
        # Normalize extensions for comparison
        orig_ext = orig_ext.replace('.', '').lower()
        if orig_ext == 'jpeg': orig_ext = 'jpg'
        
        ext = target_format.lower()
        if ext == 'jpeg': ext = 'jpg'
            
        if orig_ext == ext:
            base_output = os.path.join(output_dir, f"{name}_converted.{ext}")
            if os.path.exists(base_output) and target_format in ['JPEG', 'WEBP', 'AVIF']:
                name = f"{name}_converted_{quality}"
            else:
                name = f"{name}_converted"
            
        output_path = os.path.join(output_dir, f"{name}.{ext}")
        
        with Image.open(input_path) as img:
            # Handle RGBA to RGB conversion for formats that don't support alpha
            if target_format in ['JPEG', 'BMP'] and img.mode in ('RGBA', 'LA', 'P'):
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'RGBA':
                    # Extract the alpha channel and use it as mask
                    background.paste(img, mask=img.split()[3])
                else: 
                    # LA
                    background.paste(img, mask=img.split()[1])
                img = background
            elif img.mode == 'P':
                # Convert P mode images to RGB for general compatibility
                img = img.convert('RGB')
                
            
            save_kwargs = {}
            if target_format in ['JPEG', 'WEBP', 'AVIF']:
                save_kwargs['quality'] = int(quality)
                
            img.save(output_path, format=target_format, **save_kwargs)
            return output_path
            
    except Exception as e:
        raise Exception(f"Failed to convert {input_path}:\n{str(e)}")
