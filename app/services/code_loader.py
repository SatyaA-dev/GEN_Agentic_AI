import os

SUPPORTED_EXTENSIONS = [".py", ".java", ".js", ".ts", ".html", ".css", ".sql"]


def load_code_files(folder_path: str):
    code_files = []

    for root, _, files in os.walk(folder_path):
        for file in files:
            if any(file.endswith(ext) for ext in SUPPORTED_EXTENSIONS):
                file_path = os.path.join(root, file)

                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()

                code_files.append({
                    "file_path": file_path,
                    "content": content
                })

    return code_files