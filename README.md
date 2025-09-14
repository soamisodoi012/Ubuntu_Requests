# 🟠 Ubuntu Image Fetcher

> *"I am because we are." – Ubuntu Philosophy*

The **Ubuntu Image Fetcher** is a Python tool that mindfully connects to the global web community, fetches images, and organizes them for later sharing.  

This project demonstrates the use of Python libraries (`requests`, `os`, `urllib.parse`, `hashlib`) to download images while respecting Ubuntu principles of **community, respect, sharing, and practicality**.

---

## ✨ Features
- ✅ Download images from the web by providing URLs  
- ✅ Save images in a dedicated `Fetched_Images/` folder  
- ✅ Handle errors gracefully (no crashing if a URL fails)  
- ✅ Supports **multiple URLs** (comma-separated)  
- ✅ Auto-detects image type (`.jpg`, `.png`, `.gif`, `.webp`) via HTTP headers  
- ✅ Prevents duplicates using content hash  
- ✅ Prints meaningful success/error messages  

---

## 🚀 Usage

### 1. Clone the repository
```bash
git clone https://github.com/soamisodoi012/Ubuntu_Requests.git
cd Ubuntu_Requests
