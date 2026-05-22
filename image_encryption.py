from PIL import Image
import os
import sys


def display_banner():
    banner = """
╔══════════════════════════════════════════════════════════╗
║        🔐  IMAGE ENCRYPTION TOOL  🔐                     ║
║        SkillCraft Technology - Task 02                   ║
╚══════════════════════════════════════════════════════════╝
    """
    print(banner)


def display_menu():
    print("\n" + "="*50)
    print("         MAIN MENU")
    print("="*50)
    print("  [1] Encrypt an image (XOR with key)")
    print("  [2] Decrypt an image (XOR with key)")
    print("  [3] Encrypt an image (Pixel value swap)")
    print("  [4] Decrypt an image (Pixel value swap)")
    print("  [5] Encrypt an image (Math add key)")
    print("  [6] Decrypt an image (Math subtract key)")
    print("  [7] Exit")
    print("="*50)


def get_image_path(prompt="Enter image path: "):
    while True:
        path = input(prompt).strip().strip('"').strip("'")
        if os.path.isfile(path):
            return path
        else:
            print(f"⚠  File not found: '{path}'. Please try again.")


def get_key(prompt="Enter encryption key (1-255): "):
    while True:
        try:
            key = int(input(prompt))
            if 1 <= key <= 255:
                return key
            else:
                print("⚠  Please enter a value between 1 and 255.")
        except ValueError:
            print("⚠  Invalid input. Please enter a number.")


def get_output_path(default_name="output.png"):
    path = input(f"Enter output file path (press Enter for '{default_name}'): ").strip()
    return path if path else default_name


def xor_encrypt_decrypt(image_path, key, output_path):
    """XOR each pixel channel with the key. Same operation encrypts and decrypts."""
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()
    width, height = img.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            pixels[x, y] = (r ^ key, g ^ key, b ^ key)

    img.save(output_path)
    print(f"\n✅ Done! Output saved to: {output_path}")
    print(f"   Key used  : {key}")
    print(f"   Operation : XOR each pixel channel with key")


def swap_encrypt(image_path, key, output_path):
    """Swap pixel pairs based on key (encrypt)."""
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()
    width, height = img.size

    import random
    random.seed(key)
    coords = [(x, y) for y in range(height) for x in range(width)]
    shuffled = coords[:]
    random.shuffle(shuffled)

    new_img = Image.new("RGB", (width, height))
    new_pixels = new_img.load()

    for original, shuffled_pos in zip(coords, shuffled):
        new_pixels[shuffled_pos] = pixels[original]

    new_img.save(output_path)
    print(f"\n✅ Done! Output saved to: {output_path}")
    print(f"   Key used  : {key}")
    print(f"   Operation : Pixel position swap (shuffle)")


def swap_decrypt(image_path, key, output_path):
    """Reverse the pixel swap (decrypt)."""
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()
    width, height = img.size

    import random
    random.seed(key)
    coords = [(x, y) for y in range(height) for x in range(width)]
    shuffled = coords[:]
    random.shuffle(shuffled)

    new_img = Image.new("RGB", (width, height))
    new_pixels = new_img.load()

    for original, shuffled_pos in zip(coords, shuffled):
        new_pixels[original] = pixels[shuffled_pos]

    new_img.save(output_path)
    print(f"\n✅ Done! Output saved to: {output_path}")
    print(f"   Key used  : {key}")
    print(f"   Operation : Pixel position unswap (unshuffle)")


def math_encrypt(image_path, key, output_path):
    """Add key to each pixel channel (mod 256)."""
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()
    width, height = img.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            pixels[x, y] = ((r + key) % 256, (g + key) % 256, (b + key) % 256)

    img.save(output_path)
    print(f"\n✅ Done! Output saved to: {output_path}")
    print(f"   Key used  : {key}")
    print(f"   Operation : Add key to each pixel channel (mod 256)")


def math_decrypt(image_path, key, output_path):
    """Subtract key from each pixel channel (mod 256)."""
    img = Image.open(image_path).convert("RGB")
    pixels = img.load()
    width, height = img.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            pixels[x, y] = ((r - key) % 256, (g - key) % 256, (b - key) % 256)

    img.save(output_path)
    print(f"\n✅ Done! Output saved to: {output_path}")
    print(f"   Key used  : {key}")
    print(f"   Operation : Subtract key from each pixel channel (mod 256)")


def main():
    display_banner()

    # Check if Pillow is installed
    try:
        from PIL import Image
    except ImportError:
        print("⚠  Pillow library not found!")
        print("   Install it with: pip install Pillow")
        sys.exit(1)

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-7): ").strip()

        if choice in ('1', '2'):
            mode = "Encrypt (XOR)" if choice == '1' else "Decrypt (XOR)"
            print(f"\n--- {mode} MODE ---")
            image_path = get_image_path("Enter image path: ")
            key = get_key()
            output_path = get_output_path("encrypted_xor.png" if choice == '1' else "decrypted_xor.png")
            xor_encrypt_decrypt(image_path, key, output_path)

        elif choice == '3':
            print("\n--- ENCRYPT (Pixel Swap) MODE ---")
            image_path = get_image_path("Enter image path: ")
            key = get_key()
            output_path = get_output_path("encrypted_swap.png")
            swap_encrypt(image_path, key, output_path)

        elif choice == '4':
            print("\n--- DECRYPT (Pixel Swap) MODE ---")
            image_path = get_image_path("Enter encrypted image path: ")
            key = get_key("Enter the same key used for encryption (1-255): ")
            output_path = get_output_path("decrypted_swap.png")
            swap_decrypt(image_path, key, output_path)

        elif choice == '5':
            print("\n--- ENCRYPT (Math Add) MODE ---")
            image_path = get_image_path("Enter image path: ")
            key = get_key()
            output_path = get_output_path("encrypted_math.png")
            math_encrypt(image_path, key, output_path)

        elif choice == '6':
            print("\n--- DECRYPT (Math Subtract) MODE ---")
            image_path = get_image_path("Enter encrypted image path: ")
            key = get_key("Enter the same key used for encryption (1-255): ")
            output_path = get_output_path("decrypted_math.png")
            math_decrypt(image_path, key, output_path)

        elif choice == '7':
            print("\n👋 Thank you for using Image Encryption Tool!")
            print("   SkillCraft Technology - Task 02\n")
            break

        else:
            print("\n⚠  Invalid choice. Please enter 1 to 7.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
