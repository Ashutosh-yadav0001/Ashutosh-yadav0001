"""Convert profile.jpg to ASCII art for GitHub profile README."""
from PIL import Image
import sys

def image_to_ascii(image_path, width=45, height=22):
    """Convert an image to ASCII art."""
    # Characters from dark to light
    chars = " .:-=+*#%@"
    
    img = Image.open(image_path).convert('L')  # grayscale
    
    # Resize with aspect ratio correction (terminal chars are taller than wide)
    aspect = img.height / img.width
    new_height = int(width * aspect * 0.45)
    if new_height > height:
        new_height = height
        width = int(new_height / (aspect * 0.45))
    
    img = img.resize((width, new_height), Image.LANCZOS)
    
    pixels = list(img.getdata())
    ascii_lines = []
    for i in range(0, len(pixels), width):
        row = pixels[i:i+width]
        line = ""
        for p in row:
            idx = int(p / 256 * len(chars))
            idx = min(idx, len(chars) - 1)
            line += chars[idx]
        ascii_lines.append(line)
    
    return ascii_lines

if __name__ == "__main__":
    photo = r"C:\2026\Resume\my_portfolio\profile.jpg"
    lines = image_to_ascii(photo, width=42, height=20)
    for line in lines:
        print(line)
    
    # Also write to file
    with open(r"C:\2026\Resume\Ashutosh-yadav0001\ascii_art.txt", "w") as f:
        for line in lines:
            f.write(line + "\n")
    print("\n--- Saved to ascii_art.txt ---")
