from PIL import Image
import numpy as np

def load_image(image_path):
    """Load an image and return as a numpy array."""
    image = Image.open(image_path)
    return np.array(image)

def save_image(image_array, output_path):
    """Save a numpy array as an image."""
    image = Image.fromarray(image_array)
    image.save(output_path)

def swap_pixels(image_array):
    """Swap pixel values in the image array."""
    shape = image_array.shape
    if len(shape) == 2:
        # Grayscale image: shape (height, width)
        flat = image_array.flatten()
        for i in range(0, len(flat) - 1, 2):
            flat[i], flat[i+1] = flat[i+1], flat[i]
        return flat.reshape(shape)
    elif len(shape) == 3:
        # Color image: shape (height, width, channels)
        h, w, c = shape
        flat = image_array.reshape((h * w, c))
        for i in range(0, len(flat) - 1, 2):
            flat[i], flat[i+1] = flat[i+1].copy(), flat[i].copy()
        return flat.reshape(shape)
    else:
        # Unsupported shape, return as is
        return image_array

def xor_pixels(image_array, key=123):
    """Apply XOR operation to each pixel value with a key."""
    # Ensure the array is uint8 for pixel values
    arr = image_array.astype(np.uint8)
    # XOR operation
    arr = np.bitwise_xor(arr, key)
    return arr

def encrypt_image(image_path, output_path, method='swap', key=123):
    """Encrypt image using specified method."""
    image_array = load_image(image_path)
    if method == 'swap':
        encrypted = swap_pixels(image_array)
    elif method == 'xor':
        encrypted = xor_pixels(image_array, key)
    else:
        raise ValueError("Unsupported encryption method")
    save_image(encrypted, output_path)

def decrypt_image(image_path, output_path, method='swap', key=123):
    """Decrypt image using specified method."""
    # For swap, encryption and decryption are the same operation
    # For xor, applying xor again with same key decrypts
    return encrypt_image(image_path, output_path, method, key)

if __name__ == "__main__":
    import sys
    from PIL import Image

    def show_image(image_path):
        img = Image.open(image_path)
        img.show()

    if len(sys.argv) < 5:
        print("Usage: python image_encryption_tool.py <encrypt|decrypt> <input_image> <output_image> <method> [key]")
        print("Methods supported: swap, xor")
        sys.exit(1)

    action = sys.argv[1]
    input_image = sys.argv[2]
    output_image = sys.argv[3]
    method = sys.argv[4]
    key = int(sys.argv[5]) if len(sys.argv) > 5 else 123

    if action == 'encrypt':
        encrypt_image(input_image, output_image, method, key)
        print(f"Image encrypted using {method} method and saved to {output_image}")
        show_image(output_image)
    elif action == 'decrypt':
        decrypt_image(input_image, output_image, method, key)
        print(f"Image decrypted using {method} method and saved to {output_image}")
        show_image(output_image)
    else:
        print("Invalid action. Use 'encrypt' or 'decrypt'.")
