"""Reproduce a bounded Chinese-side style sample; requires PyMuPDF.
Usage: python zhu_profile.py SOURCE.pdf --out /tmp/zhu-metrics.json
No source prose is written to the metrics file. PDF pages are one-based.
"""
import argparse,hashlib,json,re,statistics
from pathlib import Path
import fitz
PAGES=[47,55,93,101,139,147,193,201,246,254,299,307,362,370,421,429,460,468,512,520,568,576,618,626]
NORMALIZE=str.maketrans({'﹁':'「','﹂':'」','﹃':'『','﹄':'』','︵':'（','︶':'）','︿':'〈','﹀':'〉','︽':'《','︾':'》','︰':'：','︔':'；','︐':'，','︑':'、','︒':'。','︖':'？','︕':'！'})
CJK=r'[\u3400-\u4dbf\u4e00-\u9fff]'
def page_text(page):
    # Native content-stream order checked against rendered pages 91, 419 and 421.
    # Remove glyph line breaks, not reorder columns (which would scramble rotated Latin).
    return re.sub(r'\s+','',page.get_text(sort=False)).translate(NORMALIZE)
def measure(source):
    doc=fitz.open(source); texts=[page_text(doc[p-1]) for p in PAGES]
    counts=[len(re.findall(CJK,t)) for t in texts]
    # Never join separate sampled pages; discard each page's first/last fragment.
    lengths={}
    for name,delimiter in [('clause',r'[，、；：。！？]'),('sentence',r'[。！？]')]:
        values=[len(re.findall(CJK,x)) for t in texts for x in re.split(delimiter,t)[1:-1]]
        values=[n for n in values if n]
        lengths[name]={'segments':len(values),'mean_cjk':round(statistics.mean(values),2),'median_cjk':statistics.median(values)}
    total=sum(counts); words=['的的','被','但','可是','不過','然而','使得','從而','進而','乃至','罷了','而已','雖然','儘管','或許','也許']
    return {'source_sha256':hashlib.sha256(Path(source).read_bytes()).hexdigest(),'pdf_pages':len(doc),'sample_pages':PAGES,'sample_page_cjk':dict(zip(PAGES,counts)),'sample_cjk':total,'lengths':lengths,'counts':{s:{'occurrences':sum(t.count(s) for t in texts),'per_10000_cjk':round(sum(t.count(s) for t in texts)*10000/total,2)} for s in words},'limitations':['24 purposively spaced pages, not a representative whole-book corpus.','Native PDF text includes quotations, proper names, captions and apparatus on the sampled pages; no complete OCR correction.','Substring counts are not syntactic or semantic annotation (但 also counts 但是).','No aligned English source; no causal claims about translation transformations.','Clause/sentence boundaries are operational punctuation splits, not linguistic parses.','Old 175k-character / 463-page selection and code unavailable; previous figures not reproduced.']}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('--out',required=True);a=ap.parse_args();r=measure(a.source);Path(a.out).write_text(json.dumps(r,ensure_ascii=False,indent=2));print(json.dumps(r,ensure_ascii=False,indent=2))
