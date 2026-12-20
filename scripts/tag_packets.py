"""Add reading structure to the course PDFs without changing their appearance.

Use .video-venv/bin/python scripts/tag_packets.py after rebuilding the packets.
Run with --check to verify the shipped files. Already tagged files are skipped.
"""
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import textwrap

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, BooleanObject, DecodedStreamObject, DictionaryObject,
                           NameObject, NumberObject, TextStringObject)
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
DESCRIPTIONS = json.loads(Path(__file__).with_name('packet-descriptions.json').read_text())
PACKETS = ROOT / 'packets'
GUIDES = ['evaluation-matters', 'where-ai-works-best', 'prompting-matters',
          'honesty-and-privacy-sharing', 'honesty-and-privacy-school']
FILES = [PACKETS / (name + '.pdf') for name in
         ['start-smarter', 'ai-replaces-school', 'five-big-ideas'] + [g + '-guide' for g in GUIDES]]


def dictionary(**values):
    return DictionaryObject({NameObject('/' + k): v for k, v in values.items()})


def notes_layer(page, paragraphs):
    """Searchable transcription over a full-page scan. Keep the handwriting visible."""
    buf = io.BytesIO()
    pdf = canvas.Canvas(buf, pagesize=(612, 792))
    y = 746
    for paragraph in paragraphs:
        text = pdf.beginText(36, y)
        text.setTextRenderMode(3)
        text.setFont('Helvetica', 11, 14)
        for line in textwrap.wrap(paragraph, 90):
            text.textLine(line)
            y -= 14
        y -= 10
        pdf.drawText(text)
    assert y > 20
    pdf.save()
    page.merge_page(PdfReader(buf).pages[0])


def tag_packet(path):
    reader = PdfReader(path)
    if '/StructTreeRoot' in reader.root_object:
        return
    writer = PdfWriter(clone_from=reader)
    writer.pdf_header = '%PDF-1.7'
    title = 'Start Smarter' if path.stem == 'start-smarter' else reader.metadata.title
    writer.add_metadata({'/Title': title})
    tree = writer._add_object(dictionary(Type=NameObject('/StructTreeRoot')))
    document = writer._add_object(dictionary(Type=NameObject('/StructElem'), S=NameObject('/Document'),
                                              P=tree, K=ArrayObject()))
    tree.get_object()[NameObject('/K')] = document
    writer.root_object.update(dictionary(
        Lang=TextStringObject('en-US'), MarkInfo=dictionary(Marked=BooleanObject(True)),
        ViewerPreferences=dictionary(DisplayDocTitle=BooleanObject(True)), StructTreeRoot=tree))
    parents = {}
    for number, page in enumerate(writer.pages):
        refs = ArrayObject()
        parents[number] = refs
        page.update(dictionary(StructParents=NumberObject(number), Tabs=NameObject('/S')))
        section = writer._add_object(dictionary(Type=NameObject('/StructElem'), S=NameObject('/Sect'),
                                                 P=document, K=ArrayObject()))
        document.get_object()['/K'].append(section)

        def mark(role, data, alt=None):
            if role == 'Artifact':
                return b'/Artifact BMC\n' + data + b'\nEMC\n'
            index = len(refs)
            entry = dictionary(Type=NameObject('/StructElem'), S=NameObject('/' + role),
                               P=section, Pg=page.indirect_reference, K=NumberObject(index))
            if alt:
                entry[NameObject('/Alt')] = TextStringObject(alt)
            ref = writer._add_object(entry)
            if role == 'Link':
                annotation, = page['/Annots']
                key = len(writer.pages) + number
                annotation.get_object().update(dictionary(StructParent=NumberObject(key),
                    Contents=TextStringObject('Be Smarter Than the Tool course website')))
                entry[NameObject('/K')] = ArrayObject([NumberObject(index),
                    dictionary(Type=NameObject('/OBJR'), Obj=annotation, Pg=page.indirect_reference)])
                parents[key] = ref
            refs.append(ref)
            section.get_object()['/K'].append(ref)
            return f'/{role} <</MCID {index}>> BDC\n'.encode() + data + b'\nEMC\n'

        if path.stem == 'ai-replaces-school':
            paragraphs = DESCRIPTIONS[path.stem][number]
            notes_layer(page, paragraphs)
        data = page.get_contents().get_data()
        if path.stem == 'start-smarter':
            # Chrome marked some boards as figures and left others outside the
            # original marked content. The merge dropped their structure tree.
            descriptions = iter(DESCRIPTIONS[path.stem][number])
            def lesson(match):
                body = match[1] if match[1] is not None else match[0]
                if b' Do' in body:
                    return mark('Figure', body, next(descriptions))
                if b'BT' not in body or b' 12 Tf' in body:
                    return mark('Artifact', body)
                role = 'H1' if b' 64 Tf' in body else 'H2' if b' 18 Tf' in body else 'P'
                return mark(role, body)
            data = re.sub(rb'/\w+ <</MCID \d+ >>BDC(.*?)EMC|/X\d+ Do', lesson, data, flags=re.S)
            assert not list(descriptions)
            writer.add_outline_item(page.extract_text().splitlines()[1], number)
        elif path.stem == 'five-big-ideas':
            # The poster already includes a hidden text layer. Keep that text once.
            picture = ('A student watches a word prediction, checks a $60 hoodie discounted by 20 percent '
                       'and finds $48 instead of $52, researches and improves a solar model, chooses a design '
                       'and builds it with another student.')
            data = re.sub(rb'/[\w.]+ Do', lambda m: mark('Figure', m[0], picture), data)
            lines = iter(['H1'] + ['P'] * 7)
            data = re.sub(rb'\([^()]*\) Tj', lambda m: mark(next(lines), m[0]), data)
            assert not list(lines)
            # Place the title before the image description in logical order.
            children = section.get_object()['/K']
            children[0], children[1] = children[1], children[0]
        else:
            notes = path.stem == 'ai-replaces-school'
            if notes:
                data = re.sub(rb'/[\w.]+ Do', lambda m: mark('Artifact', m[0]), data)
            index = 0
            def text_block(match):
                nonlocal index
                block = match[0]
                if b'Tj' not in block and b'TJ' not in block:
                    return block
                index += 1
                role = 'P'
                if notes:
                    if index == 1:
                        role = 'H1' if number == 0 else 'H2'
                    elif paragraphs[index-1] in ('The appealing pitch', 'Could replace some class time',
                                                  'Build knowledge yourself', 'Work with people',
                                                  'Does School Matter connection', 'AI lunch companion'):
                        role = 'H2'
                elif b' 30 Tf' in block:
                    role = 'H1'
                elif b'/F2+0 12 Tf' in block and b'TL' in block and block.count(b'Tj') == 1:
                    role = 'H2'
                elif b'besmarterthanthetool.com' in block:
                    role = 'Link'
                elif b' 23 Tf' in block or b' 9.5 Tf' in block:
                    role = 'Artifact'
                return mark(role, block)
            data = re.sub(rb'\bBT\b.*?\bET\b', text_block, data, flags=re.S)
            if notes:
                assert index == len(paragraphs)
        stream = DecodedStreamObject()
        stream.set_data(data)
        page.replace_contents(stream.flate_encode())
    nums = ArrayObject()
    for key in sorted(parents):
        nums.extend([NumberObject(key), parents[key]])
    tree.get_object().update(dictionary(ParentTree=dictionary(Nums=nums),
                                        ParentTreeNextKey=NumberObject(max(parents)+1)))
    buf = io.BytesIO()
    writer.write(buf)
    check(PdfReader(buf), path.stem)
    path.write_bytes(buf.getvalue())


def check(reader, name):
    root = reader.root_object
    assert root['/Lang'] == 'en-US' and reader.metadata.title
    assert root['/MarkInfo']['/Marked']
    tree = root['/StructTreeRoot']
    nums = tree['/ParentTree']['/Nums']
    parents = dict(zip(nums[::2], nums[1::2]))
    assert len(tree['/K']['/K']) == len(reader.pages)
    for i, page in enumerate(reader.pages):
        elements = parents[page['/StructParents']]
        content = page.get_contents().get_data()
        assert list(map(int, re.findall(rb'/MCID (\d+)', content))) == list(range(len(elements)))
        tags = [ref.get_object()['/S'] for ref in elements]
        assert ('/H1' if i == 0 or name == 'start-smarter' else '/H2') in tags
        assert '/P' in tags
        if name == 'five-big-ideas':
            children = tree['/K']['/K'][0].get_object()['/K']
            assert [t.get_object()['/S'] for t in children[:2]] == ['/H1', '/Figure']
            assert children[1].get_object()['/Alt']
        if name == 'start-smarter':
            assert [ref.get_object()['/Alt'] for ref in elements if ref.get_object()['/S']=='/Figure'] == DESCRIPTIONS[name][i]
        if name == 'ai-replaces-school':
            assert 'Crossed out' in page.extract_text()
        if name.endswith('-guide'):
            assert '/H2' in tags and '/Link' in tags
            annotation, = page['/Annots']
            assert annotation.get_object()['/A']['/URI'] == 'https://besmarterthanthetool.com'
            assert parents[annotation.get_object()['/StructParent']].get_object()['/S'] == '/Link'
    print(name, len(reader.pages), 'pages verified')


if __name__ == '__main__':
    manifest_path = ROOT / 'course-assets/manifest.json'
    manifest = json.loads(manifest_path.read_text())
    for path in FILES:
        if '--check' not in sys.argv:
            tag_packet(path)
        check(PdfReader(path), path.stem)
        for entries in manifest.values():
            if not isinstance(entries, list):
                continue
            for item in entries:
                if isinstance(item, dict) and item.get('new') == str(path.relative_to(ROOT)):
                    digest = hashlib.sha256(path.read_bytes()).hexdigest()
                    if '--check' in sys.argv:
                        assert item['sha256'] == digest and item['bytes'] == path.stat().st_size
                    else:
                        item.update(sha256=digest, bytes=path.stat().st_size)
    if '--check' not in sys.argv:
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n')
