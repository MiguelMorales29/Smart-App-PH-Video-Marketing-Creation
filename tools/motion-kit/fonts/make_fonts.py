"""woff2 from Fontsource -> ttf with latin + latin-ext joined, and a drawn peso sign when the font has none.
Get the packages first: mkdir fontsource-tgz; cd fontsource-tgz; npm pack @fontsource/shrikhand ..."""
from fontTools.ttLib import TTFont
from fontTools import merge
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
import glob,os,sys,tarfile
J={'SH':('shrikhand',400,'normal'),'AS':('alfa-slab-one',400,'normal'),'BU':('bungee',400,'normal'),'BSH':('bungee-shade',400,'normal'),'LI':('lilita-one',400,'normal'),'TI':('titan-one',400,'normal'),'RM':('rammetto-one',400,'normal'),'UL':('ultra',400,'normal'),'PF':('playfair-display',900,'normal'),'PFI':('playfair-display',900,'italic'),'OS':('old-standard-tt',400,'normal'),'OSB':('old-standard-tt',700,'normal'),'UF':('unifrakturcook',700,'normal'),'BC':('barlow-condensed',800,'normal'),'BCI':('barlow-condensed',900,'italic'),'BCM':('barlow-condensed',600,'normal'),'SX':('saira-extra-condensed',900,'normal'),'PM':('permanent-marker',400,'normal'),'SE':('special-elite',400,'normal'),'YT':('yellowtail',400,'normal'),'KS':('kaushan-script',400,'normal'),'CH':('chango',400,'normal'),'RS':('racing-sans-one',400,'normal'),'LO':('lobster',400,'normal'),'OI':('oi',400,'normal'),'RY':('rye',400,'normal'),'BV':('bevan',400,'normal'),'PO':('passion-one',900,'normal'),'SW':('sansita-swashed',900,'normal'),'KA':('kalam',700,'normal'),'BM':('bodoni-moda',900,'normal'),'LG':('league-gothic',400,'normal')}
def peso(t,sl=0):
    cm=t.getBestCmap()
    if 0x20B1 in cm or ord('P') not in cm:return False
    gs=t.getGlyphSet();g=cm[ord('P')];b=BoundsPen(gs);gs[g].draw(b);x0,y0,x1,y1=b.bounds;H=y1-y0;w=x1-x0
    rec=DecomposingRecordingPen(gs);gs[g].draw(rec)
    def draw(pen):
        rec.replay(pen);h=H*.075;e=w*.13
        for y in(y0+H*.70,y0+H*.54):
            for poly in([(x0-e+sl*(y-y0),y),(x0-e+sl*(y+h-y0),y+h),(x1+e*.6,y+h),(x1+e*.6,y)],):
                pen.moveTo(poly[0]);[pen.lineTo(q) for q in poly[1:]];pen.closePath()
    adv=t['hmtx'][g][0];n='pesoph'
    if 'glyf' in t:
        p=TTGlyphPen(None);draw(p);t.setGlyphOrder(t.getGlyphOrder()+[n]) if n not in t.getGlyphOrder() else 0;t['glyf'].glyphs[n]=p.glyph();t['glyf'].glyphOrder=t.getGlyphOrder();t['hmtx'][n]=(int(adv+w*.1),int(x0-e if (e:=w*.13) else 0))
        t['glyf'].glyphs[n].recalcBounds(t['glyf'])
    else:return None
    for c in t['cmap'].tables:
        if c.isUnicode():c.cmap[0x20B1]=n
    return True
if __name__=='__main__':
    os.makedirs('/tmp/fx',exist_ok=True)
    for k,(f,w,s) in J.items():
        tg=glob.glob(f'fontsource-tgz/fontsource-{f}-[0-9]*.tgz')[0];L=[]
        with tarfile.open(tg) as z:
            for sub in('latin','latin-ext'):
                try:d=z.extractfile(f'package/files/{f}-{sub}-{w}-{s}.woff2').read()
                except KeyError:continue
                q=f'/tmp/fx/{k}{sub}.woff2';open(q,'wb').write(d);t=TTFont(q);t.flavor=None
                for x in('GSUB','GPOS','GDEF','STAT','kern','GDEF','DSIG','fvar','HVAR','avar','gvar','MVAR'):
                    if x in t:del t[x]
                q=q[:-5]+'ttf';t.save(q);L.append(q)
        try:m=merge.Merger().merge(L) if len(L)>1 else TTFont(L[0])
        except Exception as e:print(k,'merge',str(e)[:60]);m=TTFont(L[0])
        had=0x20B1 in m.getBestCmap();r=None if had else peso(m,{'SH':.2,'PFI':.2,'BCI':.2,'KS':.15,'YT':.3}.get(k,0));m.save(f'{k}.ttf');print(k,had,r,end=' | ')
