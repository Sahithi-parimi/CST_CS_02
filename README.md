# 🔐 Image Encryption Tool
### SkillCraft Technology — Task 02

---

## 📌 Project Description

The **Image Encryption Tool** is a command-line Python application that encrypts and decrypts images using **pixel manipulation techniques**. It supports three different encryption methods:

1. **XOR Encryption** — XORs each pixel's RGB channel with a key value
2. **Pixel Swap (Shuffle)** — Randomly shuffles pixel positions using the key as a seed
3. **Math Operation** — Adds/subtracts a key value to/from each pixel channel (mod 256)

All methods are **reversible** — using the same key on an encrypted image restores the original.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔒 XOR Encrypt/Decrypt | XOR each RGB channel with a numeric key |
| 🔀 Pixel Swap Encrypt/Decrypt | Shuffle pixel positions using key as random seed |
| ➕ Math Encrypt/Decrypt | Add/subtract key from each pixel channel (mod 256) |
| 🖼️ Supports common formats | PNG, JPG, BMP, and more |
| 🛡️ Input validation | Handles missing files and invalid inputs gracefully |

---

## 📁 Project Structure

```
CST_CS_02/
│
├── image_encryption.py    # Main program file
└── README.md              # Project documentation
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.x
- Pillow library

### Step 1 — Install dependencies:
```bash
pip install Pillow
```

### Step 2 — Navigate to the project folder:
```bash
cd CST_CS_02
```

### Step 3 — Run the program:
```bash
# Windows
python image_encryption.py

# macOS / Linux
python3 image_encryption.py
```

---

## 💡 Example Usage

```
Enter your choice: 1          ← Encrypt using XOR
Enter image path: photo.png
Enter encryption key (1-255): 42
Enter output file path: encrypted.png

✅ Done! Output saved to: encrypted.png
   Key used  : 42
   Operation : XOR each pixel channel with key
```

```
Enter your choice: 2          ← Decrypt using XOR (same key)
Enter image path: encrypted.png
Enter encryption key (1-255): 42
Enter output file path: decrypted.png

✅ Done! Output saved to: decrypted.png
```

---

## 🧠 Algorithms Explained

### XOR Method
- `Encrypted_pixel = Original_pixel XOR key`
- **Self-reversible**: applying XOR twice with the same key restores the original

### Pixel Swap Method
- Uses the key as a random seed to shuffle all pixel coordinates
- Decrypt reverses the shuffle using the same seed

### Math Method
- Encrypt: `(pixel + key) mod 256`
- Decrypt: `(pixel - key) mod 256`

---

## 📋 Commands Summary

| Command | Description |
|---|---|
| `pip install Pillow` | Install required dependency |
| `python image_encryption.py` | Run on Windows |
| `python3 image_encryption.py` | Run on macOS/Linux |

---

*SkillCraft Technology — Task 02*
