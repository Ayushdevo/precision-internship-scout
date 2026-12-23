"""Bounded, repeatable resume extraction without writing uploads to disk."""
from io import BytesIO
from pathlib import Path

MAX_UPLOAD_BYTES = 2 * 1024 * 1024
MAX_TEXT_CHARS = 100_000


def extract_resume_text(uploaded_file) -> str:
    if uploaded_file is None:
        return ""
    name = getattr(uploaded_file, "name", None)
    if not isinstance(name, (str, Path)):
        raise ValueError("Resume upload must have a filename")
    extension = Path(name).suffix.casefold()
    if extension not in {".txt", ".pdf"}:
        raise ValueError("Upload a TXT or PDF resume")
    try:
        position = uploaded_file.tell()
    except (AttributeError, OSError, ValueError) as exc:
        raise ValueError("Resume upload must be a readable, seekable binary stream") from exc
    try:
        uploaded_file.seek(0)
        data = uploaded_file.read(MAX_UPLOAD_BYTES + 1)
    except (AttributeError, OSError, ValueError) as exc:
        raise ValueError("Unable to read resume upload") from exc
    finally:
        try:
            uploaded_file.seek(position)
        except (AttributeError, OSError, ValueError) as exc:
            raise ValueError("Unable to restore resume upload position") from exc
    if not isinstance(data, bytes):
        raise ValueError("Resume upload must be a binary stream")
    if not data:
        raise ValueError("Resume file is empty")
    if len(data) > MAX_UPLOAD_BYTES:
        raise ValueError("Resume must be 2 MB or smaller")
    if extension == ".txt":
        try:
            text = data.decode("utf-8-sig")
            if "\x00" in text:
                raise ValueError("TXT resume contains NUL bytes")
            if not text.strip():
                raise ValueError("No text found in TXT resume")
            if len(text) > MAX_TEXT_CHARS:
                raise ValueError("TXT resume exceeds 100,000 characters")
            return text
        except UnicodeDecodeError as exc:
            raise ValueError("Save the TXT resume using UTF-8 encoding") from exc
    import pypdf
    try:
        reader = pypdf.PdfReader(BytesIO(data))
        if reader.is_encrypted:
            raise ValueError("Upload an unencrypted PDF resume")
        if len(reader.pages) > 50:
            raise ValueError("PDF resume must contain at most 50 pages")
        chunks = []
        text_length = 0
        for page in reader.pages:
            chunk = page.extract_text() or ""
            if "\x00" in chunk:
                raise ValueError("Extracted PDF resume contains NUL bytes")
            text_length += len(chunk) + bool(chunks)
            if text_length > MAX_TEXT_CHARS:
                raise ValueError("Extracted resume text exceeds 100,000 characters")
            chunks.append(chunk)
        text = "\n".join(chunks)
        if not text.strip():
            raise ValueError("No text found; upload a text-based PDF or TXT resume")
        if len(text) > 100000:
            raise ValueError("Extracted resume text exceeds 100,000 characters")
        return text
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("Unable to read PDF; upload a valid text-based PDF or TXT resume") from exc
