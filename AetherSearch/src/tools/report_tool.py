from datetime import datetime
from pathlib import Path


def _slugify(text: str, max_len: int = 60) -> str:
    cleaned = "".join(ch.lower() if ch.isalnum() else "-" for ch in text)
    cleaned = "-".join(part for part in cleaned.split("-") if part)
    return (cleaned[:max_len] or "report").strip("-")


def save_markdown_report(task: str, markdown_text: str) -> str:
    """Save markdown report into <project_root>/Report and return absolute file path."""
    project_root = Path(__file__).resolve().parents[2]
    report_dir = project_root / "Report"
    report_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    task_slug = _slugify(task)
    file_path = report_dir / f"{timestamp}_{task_slug}.md"

    file_path.write_text(markdown_text, encoding="utf-8")
    return str(file_path)
