# 🌍 Ubuntu-Inspired Image Fetcher

> *"I am because we are"* — Ubuntu Philosophy  

This project is a simple Python script that demonstrates the Ubuntu principles of **community, respect, sharing, and practicality** by fetching images from the web and organizing them locally.  

It allows a user to provide an image URL, downloads the image using Python’s `requests` library, and saves it in a dedicated folder called **Fetched_Images**.  

---

## ✨ Features

- ✅ Prompts the user for an image URL  
- ✅ Downloads the image using the `requests` library  
- ✅ Handles HTTP errors gracefully (no crashing)  
- ✅ Automatically creates a `Fetched_Images` directory if it doesn’t exist  
- ✅ Extracts the filename from the URL or generates one if missing  
- ✅ Saves the image in **binary mode**  

---

## 📂 Project Structure

Ubuntu-Image-Fetcher/
│
├── fetch_image.py # Main Python script
├── Fetched_Images/ # Folder where images are stored (created automatically)
└── README.md # Documentation