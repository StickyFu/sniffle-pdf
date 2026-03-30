from PIL import Image

def merge_jpegs_to_pdf(files, output_pdf_path):
    images = []
    for f in files:
        img = Image.open(f).convert("RGB")
        images.append(img)

    if images:
        first_image = images[0]
        other_images = images[1:]
        first_image.save(output_pdf_path, save_all=True, append_images=other_images)
