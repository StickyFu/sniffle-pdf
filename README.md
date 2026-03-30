# 📄 Django PDF Tool

A simple Django web application that allows users to upload image or PDF files and either **merge them into a single PDF** or **convert each file into its own PDF** and download them as a ZIP archive.

---

## ✨ Features

- **Merge to PDF** — Upload multiple images or PDFs and combine them into one single PDF file, named after the first uploaded file.
- **Upload Without Merging** — Upload multiple files and convert each one into its own individual PDF, then download them all bundled in a ZIP archive.
- Drag & drop file upload support
- Live file preview with thumbnails (images) and file type icons (PDFs)
- Remove individual files before submitting
- Supports JPEG, JPG, and PDF file types

---

## 🖥️ Demo

> Upload your files → Choose a mode → Download your PDF(s)

| Mode | Input | Output |
|---|---|---|
| Merge to PDF | Multiple images / PDFs | One merged `.pdf` file |
| Upload Without Merging | Multiple images / PDFs | `.zip` containing one `.pdf` per file |

---

## 🛠️ Tech Stack

- **Backend** — Python, Django
- **PDF Processing** — Pillow
- **Frontend** — HTML, Tailwind CSS, Vanilla JavaScript

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/django-pdf-tool.git
cd django-pdf-tool
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
python manage.py migrate
```

5. **Start the development server**
```bash
python manage.py runserver
```

6. **Open your browser and go to**
```
http://127.0.0.1:8000/
```

---

## 📦 Requirements

```
Django
Pillow
```

Install all at once:
```bash
pip install Django Pillow
```

---

## 📁 Project Structure

```
django-pdf-tool/
├── yourapp/
│   ├── templates/
│   │   └── upload_merge.html    # Main UI template
│   ├── forms.py                 # ImageUploadForm
│   ├── utils.py                 # merge_jpegs_to_pdf helper
│   ├── views.py                 # Upload, merge, and convert logic
│   └── urls.py
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🔧 How It Works

### Merge to PDF
1. User uploads multiple files
2. Django receives the files and passes them to `merge_jpegs_to_pdf()`
3. A single merged PDF is returned as a file download
4. The PDF is named after the first uploaded file (e.g. `invoice.jpg` → `invoice.pdf`)
5. The temporary file is cleaned up automatically after download

### Upload Without Merging
1. User uploads multiple files
2. Each file is individually converted to PDF using Pillow
3. Files already in PDF format are passed through as-is
4. All converted PDFs are bundled into a `.zip` archive
5. The ZIP is returned as a single download (`converted_files.zip`)

---

## ⚙️ Environment Variables

For production deployment, set the following in your environment:

```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=your-domain.com
```

---

## ☁️ Deployment

This project is configured for easy deployment on [Railway](https://railway.app).

1. Push your project to GitHub
2. Connect your repo on Railway
3. Set the environment variables in the Railway dashboard
4. Railway auto-detects Django and deploys automatically

Add a `Procfile` to your project root:
```
web: gunicorn yourproject.wsgi
```

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙋‍♂️ Author

Made by [Your Name](https://github.com/yourusername)
