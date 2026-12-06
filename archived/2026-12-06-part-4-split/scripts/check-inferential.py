#!/usr/bin/env python3
"""Check preservation of the slide sequence and its single set of executable R cells."""
from pathlib import Path
import hashlib,json,re,subprocess,tempfile
ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/'_build/part3-consolidation'


def check():
    # Part 3 became a PowerPoint deck on 6 December 2026 (decks/probability-distributions/);
    # its historical QMD is archived. This guard now covers the Part 4 lecture notes only.
    name = '04-statistical-inference-and-estimation'
    sources = {name: (ROOT/'lessons'/(name+'.qmd')).read_text()}
    source='\n'.join(sources.values())
    ids=re.findall(r'\.source-slide #(part3-[\w-]+)',source)
    manifest=json.loads((ROOT/'instructor/inferential-original-content-manifest.json').read_text())
    from course_sections import inferential_blocks
    assert len(ids)==len(set(ids))==108, 'Preserve every Part 4 historical teaching position once'
    for name, text in sources.items():
        assert [key for key,_ in inferential_blocks(text)] == manifest['teaching_order_2026_11_20'][name], ('Approved teaching order changed', name)
    assert sources['04-statistical-inference-and-estimation'].index('#inference-sampling-distributions') < sources['04-statistical-inference-and-estimation'].index('#part3-02-slide-12') < sources['04-statistical-inference-and-estimation'].index('#part3-02-slide-06'), 'Sampling distributions and CLT must precede confidence intervals'
    assert not re.search(r'Excel|CONFIDENCE[.]|NORM[.]DIST|BINOM[.]DIST|POISSON[.]DIST|```python',source)
    cells=re.findall(r'^```\{r\}\n(.*?)^```',source,re.M|re.S)
    # The JSON also keeps the archived Part 3 examples (keys 1-*); check the Part 4 ones.
    codes={k:v for k,v in json.loads((ROOT/'scripts/inferential-r-examples.json').read_text()).items() if not k.startswith('1-')}
    actual={}
    for cell in cells:
        match=re.match(r'#\| label: inferential-([\d-]+)\n(.*)',cell,re.S)
        assert match,'Every executable example needs a stable slide label'
        actual[match[1]]=match[2].strip()
    assert len(cells)==len(actual)==len(codes)==26
    assert actual=={k:v.strip() for k,v in codes.items()},'Canonical notebook R cells differ from the documented examples'
    manifest=json.loads((ROOT/'instructor/inferential-original-content-manifest.json').read_text())
    from course_sections import inferential_blocks, r_panel
    # Runnable examples now occupy their own later slides so the PDF separates
    # theory from R. Keep them complete and labelled without requiring them to
    # sit inside the original source-slide position.
    code_slides = re.findall(
        r'^:::::: \{\.source-slide #code-example-r-example-([\d-]+) \.r-code-slide\}\n(.*?)(?=^:::::: \{\.source-slide #|\Z)',
        source, re.M | re.S)
    panels = {}
    for code_key, code_slide in code_slides:
        code_key = '-'.join(str(int(part)) for part in code_key.split('-'))
        panel = r_panel(code_slide)
        assert panel and '**Before running:**' in panel[0] and '**Read the result:**' in panel[0], code_key
        assert code_key not in panels, ('Duplicate code slide', code_key)
        panels[code_key] = code_slide
    assert set(panels) == set(codes), 'Every explained R cell must have its own later slide'
    for key, block in (pair for text in sources.values() for pair in inferential_blocks(text)):
        panel=r_panel(block)
        assert panel is None, ('R examples must be on separate slides', key)
        if key in manifest.get('native_markdown_bodies', {}):
            assert hashlib.sha256(block.strip().encode()).hexdigest()==manifest['native_markdown_bodies'][key],('Native teaching content changed',key)
        elif key in manifest.get('authorized_visual_updates', {}):
            assert hashlib.sha256(block.strip().encode()).hexdigest()==manifest['authorized_visual_updates'][key]['sha256'],('Authorized slide changed',key)
        elif key in manifest['unchanged_slide_bodies_excluding_R']:
            assert hashlib.sha256(block.strip().encode()).hexdigest()==manifest['unchanged_slide_bodies_excluding_R'][key],('Original theory changed',key)
    # Every recovered source resource remains attached to its original teaching position.
    catalog=json.loads((ROOT/'instructor/inferential-resource-recovery.json').read_text())
    blocks=dict(pair for text in sources.values() for pair in inferential_blocks(text))
    recovered=set()
    for resource in catalog['resources']:
        for key in [k for k in resource['placements'] if k in blocks]:
            assert resource['active_url'] in blocks[key], ('Missing recovered URL',key,resource['id'])
            image='clt-video-qr.svg' if resource['id']=='clt-video' else 'resources/'+resource['id']+'.svg'
            assert image in blocks[key] and (ROOT/'assets/inferential-statistics'/image).exists(), ('Missing recovered QR',key,resource['id'])
            for original_image in resource.get('linked_original_images',{}).get(key,[]):
                if '../'+original_image in blocks[key]:
                    pattern=r'\[!\[[^\]]*\]\(\.\./'+re.escape(original_image)+r'\)(?:\{[^}]*\})?\]\('+re.escape(resource['active_url'])+r'\)'
                    assert re.search(pattern,blocks[key]), ('Original image link missing',key,original_image)
            recovered.add((key,resource['id']))
    assert len(recovered)==15, 'Part 4 keeps its 15 recovered resource placements'
    extra=r'''
stopifnot(choose(3,2)==3, choose(10,2)==45, abs(dbinom(2,3,.5)-3/8)<1e-12)
stopifnot(abs(dbinom(2,10,.5)-.0439453125)<1e-12)
stopifnot(abs(dpois(x=15,lambda=20)-.0516488535317584)<1e-12)
stopifnot(abs(punif(q=9,min=8,max=12)-.25)<1e-12)
stopifnot(abs(pexp(0.1,rate=20)-(1-exp(-2)))<1e-12, abs(pexp(0.1,rate=20)-.8646647167633873)<1e-12)
stopifnot(abs(punif(q=10.1,min=9.8,max=10.2,lower.tail=FALSE)-.25)<1e-12)
stopifnot(abs(pnorm(90,70,6,lower.tail=FALSE)-.0004290603331968)<1e-12)
stopifnot(nrow(paired)==30,nrow(salaries)==30,nrow(majors)==30)
stopifnot(sum(beverages)==200,all(expected>5),abs(sum((beverages-expected)^2/expected)-8.42857142857143)<1e-10)
stopifnot(abs(chi$p.value-.01478287719483942)<1e-10)
stopifnot(nrow(methods)==15,nrow(teaching)==8,nrow(houses)==10)
stopifnot(all(is.finite(coef(simple))),all(is.finite(coef(multiple))))
stopifnot(abs(summary(simple)$r.squared-.89546108625675147)<1e-10)
'''
    BUILD.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='part3-r-check-') as temp:
        p=Path(temp)
        # The source's optional MASS candidate fitting can issue optimiser warnings;
        # retain the calculation and check its final estimates/AIC for finiteness.
        code='options(digits=7)\npdf('+json.dumps(str(p/'plots.pdf'))+')\n'+'\n'.join(cells)+extra+'\ndev.off()\n'
        script=p/'check.R';script.write_text(code)
        result=subprocess.run(['Rscript','--vanilla',str(script)],cwd=ROOT,capture_output=True,text=True)
        (BUILD/'r-checks.log').write_text(result.stdout+result.stderr)
        if result.returncode:raise RuntimeError(result.stderr)
    report={'part4_historical_positions':108,'explained_R_cells':26,'native_markdown_bodies_checked':len(manifest.get('native_markdown_bodies',{})),'unchanged_theory_bodies_checked':len(set(manifest['unchanged_slide_bodies_excluding_R'])-set(manifest.get('authorized_visual_updates',{}))),'authorized_slide_bodies_checked':len(manifest.get('authorized_visual_updates',{})),'numerical_checks':'passed'}
    (BUILD/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)

if __name__=='__main__':check()
