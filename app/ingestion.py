
from pathlib import Path
import re


# Find headings such as:
# ## 3. Medical certificate
SECTION_PATTERN = re.compile(
    r"^##\s+(\d+)\.\s+(.+?)\s*$",
    re.MULTILINE
)


def load_policy_sections(policy_directory="policies"):
    """
    Read Markdown policy files and split them
    into numbered sections.
    """

    policy_path = Path(policy_directory)

    if not policy_path.exists():
        raise FileNotFoundError(
            f"Policy directory not found: {policy_path}"
        )

    sections = []

    # Find every Markdown policy file
    policy_files = sorted(policy_path.glob("*.md"))

    if not policy_files:
        raise FileNotFoundError(
            f"No Markdown files found in {policy_path}"
        )

    for file_path in policy_files:

        # Read the original document
        document_text = file_path.read_text(
            encoding="utf-8"
        )

        # Find all numbered section headings
        headings = list(
            SECTION_PATTERN.finditer(document_text)
        )

        for index, heading in enumerate(headings):

            section_number = heading.group(1)
            section_title = heading.group(2)

            # Start immediately after the heading
            content_start = heading.end()

            # Stop at the next section heading
            if index + 1 < len(headings):
                content_end = headings[index + 1].start()
            else:
                content_end = len(document_text)                                                                                                            

            section_content = document_text[
                content_start:content_end
            ].strip()
                                                                                                                                                                                                                                                                                                                                                                                                                                                                              
            # Save the section                                                                                                                                                                               and its source information
            sections.append({
                "doc_id": file_path.stem,
                "section": section_number,
                "title": section_title,
                "content": section_content
            })

    return sections
