# import os
# import tempfile
# import threading
# from django.shortcuts import render
# from django.http import FileResponse
# from .forms import ImageUploadForm
# from .utils import merge_jpegs_to_pdf

# def _cleanup(path):
#     """Delete temp file after a short delay to allow response streaming."""
#     import time
#     time.sleep(5)
#     try:
#         os.unlink(path)
#     except OSError:
#         pass

# def upload_and_merge(request):
#     if request.method == "POST":
#         files = request.FILES.getlist("images")
#         if files:
#             # Use the first file's name (without extension) as the PDF name
#             first_name = os.path.splitext(files[0].name)[0]
#             pdf_filename = f"{first_name}.pdf"

#             tmp_pdf = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
#             tmp_pdf.close()

#             merge_jpegs_to_pdf(files, tmp_pdf.name)

#             # Schedule cleanup after response is sent
#             threading.Thread(target=_cleanup, args=(tmp_pdf.name,), daemon=True).start()

#             return FileResponse(
#                 open(tmp_pdf.name, "rb"),
#                 as_attachment=True,
#                 filename=pdf_filename,
#             )

#     return render(request, "upload_merge.html", {"form": ImageUploadForm()})

import os
import io
import zipfile
import tempfile
import threading
from django.shortcuts import render
from django.http import FileResponse, HttpResponse
from .forms import ImageUploadForm
from .utils import merge_jpegs_to_pdf


def _cleanup(path):
    import time
    time.sleep(5)
    try:
        os.unlink(path)
    except OSError:
        pass


def _file_to_pdf_bytes(f):
    """Convert a single uploaded file to PDF bytes."""
    from PIL import Image
 

    name = f.name.lower()

    # Already a PDF — return as-is
    if name.endswith('.pdf'):
        return f.read()

    # Image — convert via Pillow
    img = Image.open(f)
    if img.mode in ('RGBA', 'P'):
        img = img.convert('RGB')

    pdf_buffer = io.BytesIO()
    img.save(pdf_buffer, format='PDF')
    return pdf_buffer.getvalue()


def upload_and_merge(request):
    if request.method == "POST":
        mode = request.POST.get("mode", "merge")
        files = request.FILES.getlist("images")

        if not files:
            return render(request, "upload_merge.html", {
                "form": ImageUploadForm(),
                "error": "Please upload at least one file."
            })

        # ── MODE: individual — each file → its own PDF → ZIP ─────────────
        if mode == "individual":
            zip_buffer = io.BytesIO()
            with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
                for f in files:
                    stem = os.path.splitext(f.name)[0]
                    pdf_bytes = _file_to_pdf_bytes(f)
                    zf.writestr(f"{stem}.pdf", pdf_bytes)

            zip_buffer.seek(0)
            response = HttpResponse(zip_buffer, content_type="application/zip")
            response["Content-Disposition"] = 'attachment; filename="converted_files.zip"'
            return response

        # ── MODE: merge — all files → single PDF ─────────────────────────
        first_name = os.path.splitext(files[0].name)[0]
        pdf_filename = f"{first_name}.pdf"

        tmp_pdf = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        tmp_pdf.close()

        merge_jpegs_to_pdf(files, tmp_pdf.name)
        threading.Thread(target=_cleanup, args=(tmp_pdf.name,), daemon=True).start()

        return FileResponse(
            open(tmp_pdf.name, "rb"),
            as_attachment=True,
            filename=pdf_filename,
        )

    return render(request, "upload_merge.html", {"form": ImageUploadForm()})