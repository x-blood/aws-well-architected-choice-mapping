# AWS Well-Architected Framework Best Practice Extraction Process

## Overview

This document describes the process used to extract AWS Well-Architected Framework Operational Excellence Pillar best practices from PDF documents and convert them into structured markdown files and Japanese checklists.

## Process Flow

### 1. PDF Content Extraction
- Use `pdfplumber` library to read PDF content
- Search for specific OPS best practice sections (e.g., OPS01-BP01, OPS02-BP01)
- Extract content from "Implementation guidance" sections
- Handle multi-page content by checking subsequent pages

### 2. Content Parsing
Extract the following sections from each best practice:
- **Title**: The best practice identifier and name
- **Description**: Main description paragraph
- **Desired outcome**: Bulleted list of expected outcomes
- **Common anti-patterns**: Examples of what not to do
- **Benefits**: Why this best practice matters
- **Risk level**: High/Medium/Low risk if not implemented
- **Implementation guidance**: Detailed steps and recommendations
- **Resources**: Related best practices and documentation

### 3. Markdown File Generation
- Create structured markdown files in `prepare/` directory
- Format content with proper headers and bullet points
- Maintain original English content without translation

### 4. Japanese Checklist Creation
- Extract actionable items from Implementation guidance
- Translate to Japanese
- Create checkbox format for practical use
- Save in appropriate OPS directory structure

## Key Code Patterns

### PDF Search Pattern
```python
# Search for best practice with Implementation guidance
if page_text and f'OPS{section}-BP{number}' in page_text and 'Implementation guidance' in page_text:
    # Extract content
```

### Content Boundary Detection
```python
# Stop at next best practice or OPS section
next_bp = f"OPS{section}-BP{next_number}"
next_ops = f"OPS{next_section}-"
if (next_bp in line and current_bp not in line) or (next_ops in line):
    break
```

### Multi-page Handling
```python
# Check next page if content continues
if capture and page_num + 1 < len(pdf.pages):
    next_page = pdf.pages[page_num + 1]
    # Continue extraction until boundary found
```

## Directory Structure

```
project/
├── docs/
│   └── wellarchitected-operational-excellence-pillar.pdf
├── prepare/
│   ├── OPS01-BP01.md
│   ├── OPS01-BP02.md
│   └── ...
├── lenses/aws_well-architected_framework/operational_excellence_pillar/
│   ├── OPS01/
│   │   ├── OPS01-BP01_checklist.md
│   │   └── ...
│   ├── OPS02/
│   └── OPS03/
└── scripts/
    └── extract_ops_bp.py
```

## Usage Examples

### Manual Extraction (AI-assisted)
```python
# Extract specific best practice
content = extract_ops_bp_content(pdf_path, "01", "01")  # OPS01-BP01
```

### Batch Processing
```bash
# Process multiple best practices
for bp in {01..06}; do
    python scripts/extract_ops_bp.py docs/wellarchitected-operational-excellence-pillar.pdf 01 $bp
done
```

## Translation Guidelines

### Implementation Guidance to Checklist
1. **Identify Action Items**: Look for imperative statements and recommendations
2. **One Sentence = One Checkbox**: Break complex sentences into discrete actions
3. **Maintain Technical Accuracy**: Preserve AWS service names and technical terms
4. **Group Related Items**: Organize under logical section headers

### Japanese Translation Patterns
- **Understand** → 理解する
- **Identify** → 特定する  
- **Establish** → 確立する
- **Define** → 定義する
- **Implement** → 実装する
- **Provide** → 提供する

## Quality Assurance

### Content Validation
- Verify all sections are extracted completely
- Check for proper boundary detection between best practices
- Ensure Implementation guidance is captured accurately

### Checklist Validation  
- Each checklist item should be actionable
- Items should be specific and measurable
- Japanese translation should be natural and accurate
- Technical terms should remain consistent

## Future Enhancements

1. **Automated Translation**: Integrate translation API for consistency
2. **Template Standardization**: Create templates for different best practice types
3. **Validation Scripts**: Automated checks for content completeness
4. **Multi-language Support**: Extend beyond Japanese translation

## Troubleshooting

### Common Issues
- **Missing Content**: Check PDF page boundaries and search patterns
- **Incomplete Extraction**: Verify multi-page handling logic
- **Translation Inconsistency**: Use standardized term dictionary

### Debug Tips
- Print page numbers where content is found
- Log boundary detection events
- Validate extracted content length and structure
