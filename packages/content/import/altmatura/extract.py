import pathlib, pypdfium2 as pdfium, sys
root = pathlib.Path.home() / 'Documents/Matura'
out = pathlib.Path('mt')
for pdf in sorted(root.rglob('*.pdf')):
    dst = out / pdf.parent.name / (pdf.stem + '.txt')
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        continue
    try:
        doc = pdfium.PdfDocument(str(pdf))
        txt = '\n'.join(f'<<<PAGE {i + 1}>>>\n' + doc[i].get_textpage().get_text_range() for i in range(len(doc)))
    except Exception as ex:
        txt = f'ERROR {ex}'
    dst.write_text(txt)
print('ok')
