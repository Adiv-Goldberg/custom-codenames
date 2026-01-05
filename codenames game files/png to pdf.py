import img2pdf
import os

def convert_pngs_to_multipage_pdf(png_files, output_pdf_path):
    """
    Converts a list of PNG image files into a single multi-page PDF.

    Args:
        png_files (list): A list of file paths to the PNG images.
        output_pdf_path (str): The desired path for the output PDF file.
    """
    try:
        with open(output_pdf_path, "wb") as f:
            f.write(img2pdf.convert(png_files))
        print(f"Successfully created multi-page PDF at: {output_pdf_path}")
    except Exception as e:
        print(f"An error occurred: {e}")
        raise

if __name__ == "__main__":
    # Example usage:
    # Replace these with the actual paths to your PNG files
    # and your desired output PDF path.
    image_directory = r"C:\Users\adivg\Downloads\codenames\box"
    files = os.listdir(image_directory)
    png_files_to_convert = [
        os.path.join(image_directory, f) for f in files]
    output_pdf = "box.pdf"

    convert_pngs_to_multipage_pdf(png_files_to_convert, output_pdf)