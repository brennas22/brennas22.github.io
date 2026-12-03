#!/usr/bin/env python3
"""Extract a file-bounded EPUB chapter into a local evidence bundle (stdlib only).

Does not repair OCR, author lessons, download sources, or change the website.
"""
import argparse
import hashlib
import json
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

EPUB_TYPE = '{http://www.idpf.org/2007/ops}type'
BLOCKS = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'ul', 'ol', 'dl', 'table', 'figure', 'img', 'figcaption'}


def local(tag):
    return tag.rsplit('}', 1)[-1]


def words(element):
    return re.sub(r'\s+', ' ', ''.join(element.itertext())).strip()


def member_path(base, href):
    parsed = urlsplit(href)
    if parsed.scheme or parsed.netloc:
        raise ValueError('External EPUB reference: ' + href)
    member = posixpath.normpath(posixpath.join(posixpath.dirname(base), unquote(parsed.path)))
    if member.startswith(('../', '/')) or member in ('.', '..'):
        raise ValueError('Unsafe EPUB member: ' + href)
    return member, unquote(parsed.fragment)


def read_package(book):
    container = ET.fromstring(book.read('META-INF/container.xml'))
    rootfile = next(e for e in container.iter() if local(e.tag) == 'rootfile')
    opf = rootfile.attrib['full-path']
    package = ET.fromstring(book.read(opf))
    manifest_node = next(e for e in package if local(e.tag) == 'manifest')
    manifest = {e.attrib['id']: e.attrib for e in manifest_node}
    spine_node = next(e for e in package if local(e.tag) == 'spine')
    spine = [member_path(opf, manifest[e.attrib['idref']]['href'])[0] for e in spine_node if local(e.tag) == 'itemref']
    nav_item = next((i for i in manifest.values() if 'nav' in i.get('properties', '').split()), None)
    if not nav_item:
        raise ValueError('No EPUB 3 navigation document; inspect the NCX manually.')
    nav_path, _ = member_path(opf, nav_item['href'])
    nav = ET.fromstring(book.read(nav_path))
    toc = next((e for e in nav.iter() if local(e.tag) == 'nav' and 'toc' in e.get(EPUB_TYPE, '').split()), None)
    if toc is None:
        raise ValueError('No labelled table of contents; inspect navigation manually.')
    chapters, seen = [], set()
    for link in toc.iter():
        if local(link.tag) != 'a':
            continue
        title = words(link)
        match = re.match(r'^(\d+)\.\s+(.+)$', title)
        if not match:
            continue
        number = int(match[1])
        if number in seen:
            raise ValueError(f'Duplicate chapter number in TOC: {number}')
        seen.add(number)
        file, fragment = member_path(nav_path, link.attrib['href'])
        if file not in spine:
            raise ValueError(f'Chapter {number} is absent from the spine.')
        chapters.append({'number': number, 'title': match[2], 'file': file, 'fragment': fragment, 'spine_index': spine.index(file)})
    chapters.sort(key=lambda c: c['spine_index'])
    if not chapters:
        raise ValueError('No numbered chapter links matched; inspect the TOC manually.')
    metadata = {}
    metadata_node = next(e for e in package if local(e.tag) == 'metadata')
    for element in metadata_node:
        if local(element.tag) in ('title', 'creator', 'publisher', 'date', 'language', 'description', 'identifier'):
            metadata.setdefault(local(element.tag), []).append(words(element))
    # Preserve all TOC links as possible end boundaries, including acknowledgements/index.
    links = []
    for link in toc.iter():
        if local(link.tag) == 'a' and link.get('href'):
            file, fragment = member_path(nav_path, link.attrib['href'])
            if file in spine:
                links.append({'file': file, 'fragment': fragment, 'index': spine.index(file), 'title': words(link)})
    return metadata, spine, chapters, links


def describe_block(element, file, page):
    kind = local(element.tag)
    record = {'kind': kind, 'source_file': file, 'printed_page': page, 'id': element.get('id'), 'text': words(element)}
    if kind == 'table':
        record['html'] = ET.tostring(element, encoding='unicode')
        record['rows'] = [
            [{'kind': local(c.tag), 'text': words(c), 'rowspan': c.get('rowspan', '1'), 'colspan': c.get('colspan', '1')}
             for c in row if local(c.tag) in ('th', 'td')]
            for row in element.iter() if local(row.tag) == 'tr'
        ]
    if kind != 'table':
        tables = [describe_block(t, file, page) for t in element.iter() if local(t.tag) == 'table']
        if tables:
            record['tables'] = tables
    captions = [words(c) for c in element.iter() if local(c.tag) == 'figcaption']
    if captions:
        record['captions'] = captions
    images = []
    for image in element.iter():
        if local(image.tag) == 'img' and image.get('src'):
            asset, _ = member_path(file, image.attrib['src'])
            images.append({'source_member': asset, 'alt': image.get('alt', '')})
    if images:
        record['images'] = images
    return record


def extract(book_path, chapter_number, output, assets):
    with zipfile.ZipFile(book_path) as book:
        metadata, spine, chapters, links = read_package(book)
        chapter = next((c for c in chapters if c['number'] == chapter_number), None)
        if chapter is None:
            raise ValueError(f'Chapter {chapter_number} not found. Use --list-chapters.')
        start = chapter['spine_index']
        later = [link for link in links if link['index'] > start]
        boundary = min(later, key=lambda link: link['index']) if later else None
        same_file_other_chapters = [c for c in chapters if c['number'] != chapter_number and c['spine_index'] == start]
        if chapter['fragment'] or same_file_other_chapters or (boundary and boundary['fragment']):
            raise ValueError('Fragment-bounded chapters need manual boundary inspection; this helper only extracts full-file boundaries.')
        end = boundary['index'] if boundary else len(spine)
        files = spine[start:end]
        pages, warnings, raw_files = [], [], {}
        for file in files:
            raw = book.read(file)
            root = ET.fromstring(raw)
            body = next((e for e in root if local(e.tag) == 'body'), None)
            if body is None:
                raise ValueError('XHTML body missing: ' + file)
            page = None
            page_labels = []
            blocks = []
            def walk(element):
                nonlocal page
                types = element.get(EPUB_TYPE, '').split()
                if 'pagebreak' in types:
                    page = element.get('title') or element.get('aria-label') or element.get('id')
                    page_labels.append(page)
                if local(element.tag) in BLOCKS:
                    record = describe_block(element, file, page)
                    nested = [e for e in element.iter() if e is not element and 'pagebreak' in e.get(EPUB_TYPE, '').split()]
                    if nested:
                        labels = [e.get('title') or e.get('aria-label') or e.get('id') for e in nested]
                        record['pagebreaks_within'] = labels
                        page_labels.extend(labels)
                        page = labels[-1]
                    blocks.append(record)
                    return  # Keep table/figure/list grouping; do not duplicate descendant prose.
                for child in element:
                    walk(child)
            walk(body)
            if not page_labels:
                warnings.append('No explicit printed-page marker in ' + file + '; do not infer one from its filename.')
            raw_name = f'{len(raw_files)+1:03d}-{posixpath.basename(file)}'
            raw_files[raw_name] = raw
            pages.append({'source_file': file, 'printed_pages': page_labels, 'raw_xhtml': 'xhtml/' + raw_name, 'blocks': blocks})
        warnings.insert(0, 'Raw extraction only: review OCR, reading order, continued tables, figure labels, and captions against the source.')
        bundle = {
            'format': 'wine-chapter-source-v1',
            'book': {'filename': book_path.name, 'sha256': hashlib.sha256(book_path.read_bytes()).hexdigest(), 'metadata': metadata},
            'chapter': chapter, 'next_boundary': boundary, 'pages': pages, 'warnings': warnings,
        }
        all_assets = sorted({image['source_member'] for page in pages for block in page['blocks'] for image in block.get('images', [])})
        missing = [asset for asset in all_assets if asset not in book.namelist()]
        if missing:
            raise ValueError('Missing referenced image assets: ' + ', '.join(missing))
        if output.exists():
            raise ValueError('Output already exists; choose a new directory to avoid overwriting evidence.')
        output.mkdir(parents=True)
        (output / 'xhtml').mkdir()
        for filename, raw in raw_files.items():
            (output / 'xhtml' / filename).write_bytes(raw)
        bundle['assets'] = []
        if assets:
            (output / 'assets').mkdir()
        for asset in all_assets:
            name = hashlib.sha256(asset.encode()).hexdigest()[:10] + '-' + posixpath.basename(asset)
            record = {'source_member': asset, 'local_file': 'assets/' + name if assets else None}
            if assets:
                (output / 'assets' / name).write_bytes(book.read(asset))
            bundle['assets'].append(record)
        (output / 'source.json').write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + '\n')
        return {'chapter': chapter_number, 'title': chapter['title'], 'xhtml_files': len(files), 'printed_pages': [label for p in pages for label in p['printed_pages']], 'images': len(all_assets), 'tables': sum(b['kind'] == 'table' for p in pages for b in p['blocks']), 'output': str(output)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('epub', type=Path)
    parser.add_argument('--list-chapters', action='store_true')
    parser.add_argument('--chapter', type=int)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--extract-assets', action='store_true')
    args = parser.parse_args()
    if args.list_chapters:
        with zipfile.ZipFile(args.epub) as book:
            metadata, _, chapters, _ = read_package(book)
        print(json.dumps({'metadata': metadata, 'chapters': chapters}, ensure_ascii=False, indent=2))
        return
    if args.chapter is None or args.output is None:
        parser.error('Provide --chapter and --output, or use --list-chapters.')
    print(json.dumps(extract(args.epub, args.chapter, args.output, args.extract_assets), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, StopIteration, OSError, zipfile.BadZipFile, ET.ParseError) as error:
        sys.exit('Extraction failed: ' + (str(error) or type(error).__name__))
