from datetime import datetime
from pathlib import Path

from docx import Document


def create_word_document(title: str, content: str) -> str:
    """
    Create a Microsoft Word document and save it in the output folder.

    Args:
        title: Title of the document.
        content: Main content of the document.

    Returns:
        Path of the generated Word document.
    """

    # Create the output directory if it doesn't exist
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    # Generate a unique filename using the current timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = output_dir / f"document_{timestamp}.docx"

    # Create the Word document
    document = Document()

    # Add title
    document.add_heading(title, level=1)

    # Add content
    #document.add_paragraph(content)
    for paragraph in content.split("\n"):
        
      if paragraph.strip():
          document.add_paragraph(paragraph)

    # Save the document
    document.save(file_path)

    return str(file_path)