"""Turkish, offline HTML quality reports. Inputs are validated gds.audit results."""
from html import escape
import json
from pathlib import Path
import uuid
from datetime import datetime, timezone

LABELS = {'art-direction':'Sanat yönetimi','character-quality':'Karakter kalitesi','animation-quality':'Animasyon kalitesi','visual-consistency':'Görsel tutarlılık','ui-ux':'Oyun arayüzü ve deneyimi','game-feel':'Oyun hissi','vfx':'Görsel efektler','audio-feedback':'Ses geri bildirimi','technical-performance':'Teknik performans','production-readiness':'Üretime hazırlık'}
PROFILES = {
 'balanced': [10,10,10,10,10,10,10,10,10,10],
 'platform-fighter': [7,10,17,8,8,16,8,6,12,8],
 'mobile-puzzle': [8,4,8,10,20,15,7,6,12,10],
 'platformer-arcade': [8,8,16,8,10,18,7,5,12,8],
 'rpg': [12,15,10,10,13,8,7,8,9,8],
 'strategy-simulation': [7,4,6,10,22,8,5,6,18,14],
 '3d': [12,10,12,10,10,10,6,6,16,8],
}
PROFILE_LABELS={'balanced':'Dengeli','platform-fighter':'Platform dövüşü','mobile-puzzle':'Mobil bulmaca','platformer-arcade':'Platform / arcade','rpg':'RPG / roguelike RPG','strategy-simulation':'Strateji / simülasyon','3d':'3D odaklı'}
ALIASES={'platform-fighter':'platform-fighter','platform fighting':'platform-fighter','casual-mobile-puzzle':'mobile-puzzle','puzzle':'mobile-puzzle','mobile-puzzle':'mobile-puzzle','casual':'mobile-puzzle','hypercasual':'mobile-puzzle','2d-platformer':'platformer-arcade','platformer':'platformer-arcade','arcade':'platformer-arcade','rpg':'rpg','strategy':'strategy-simulation','simulation':'strategy-simulation','3d':'3d'}


def resolve_profile(genres, requested='auto'):
    if requested!='auto':
        if requested not in PROFILES:raise ValueError('Unknown scoring profile')
        return requested,'Kullanıcı tarafından seçilen profil'
    choices={ALIASES[g.lower()] for g in genres if g.lower() in ALIASES}
    if len(choices)==1:return next(iter(choices)),'Projedeki doğrulanmış tür kaydından seçildi'
    return 'balanced','Tür belirsiz veya birden fazla profil eşleşti; dengeli varsayım kullanıldı'


def summarize(report, profile):
    weights=dict(zip(LABELS,PROFILES[profile]));rows={r['category']:r for r in report['categories']}
    applicable=[k for k in LABELS if rows[k]['status']!='not-applicable']
    assessed=[k for k in applicable if rows[k]['status']=='assessed']
    total_weight=sum(weights[k] for k in applicable);covered=sum(weights[k] for k in assessed)
    score=sum(rows[k]['score']*weights[k] for k in assessed)/covered if covered else None
    complete=bool(applicable) and len(assessed)==len(applicable)
    return {'profile':profile,'weights':weights,'applicable':len(applicable),'assessed':len(assessed),
      'weighted_coverage':round(covered/total_weight*100,1) if total_weight else None,
      'overall_score':round(score,1) if complete else None,'assessed_score':round(score,1) if score is not None else None,
      'complete':complete,'excluded':[k for k in LABELS if k not in applicable]}


def priority(rec):
    if rec.get('release_blocker'):
        if rec.get('severity')!='critical' or not rec.get('blocker_reason','').strip():
            raise ValueError('P0 requires critical severity and an explicit release-blocker reason')
        return 'P0'
    if rec.get('severity') in ('critical','major') or rec['impact']>=4:return 'P1'
    if rec['impact']>=2:return 'P2'
    return 'P3'


def comparison(current, previous, summary):
    if not previous:return {'compatible':False,'reason':'Önceki denetim eklenmedi.','deltas':{},'overall_delta':None}
    keys=['project_id','device','scenario','protocol_id']
    if any(not current.get(k) or current.get(k)!=previous.get(k) for k in keys):
        return {'compatible':False,'reason':'Proje, cihaz, senaryo ve değerlendirme protokolü aynı ve dolu olmalı.','deltas':{},'overall_delta':None}
    if current.get('is_example',False)!=previous.get('is_example',False):
        return {'compatible':False,'reason':'Örnek veri ile gerçek denetim karşılaştırılamaz.','deltas':{},'overall_delta':None}
    old={r['category']:r for r in previous['categories']};deltas={};excluded=[]
    for row in current['categories']:
        prior=old[row['category']]
        signature=lambda r: sorted((c['name'],c['kind'],c['weight']) for c in r.get('criteria',[]))
        if row['status']=='assessed' and prior['status']=='assessed' and signature(row)==signature(prior):
            deltas[row['category']]=round(row['score']-prior['score'],1)
        elif row['status']!='not-applicable' or prior['status']!='not-applicable':excluded.append(row['category'])
    before_summary=summarize(previous,summary['profile'])
    overall=None
    if summary['complete'] and before_summary['complete'] and not excluded and summary['excluded']==before_summary['excluded']:
        overall=round(summary['overall_score']-before_summary['overall_score'],1)
    return {'compatible':True,'reason':'Önceki skorlar aynı tür ağırlıklarıyla yeniden hesaplandı. Ölçütleri değişen veya eksik kategorilerin farkı gösterilmez.',
      'deltas':deltas,'overall_delta':overall,'excluded':excluded,'before_summary':before_summary}


def number(n):return '—' if n is None else f'{n:.1f}'.replace('.',',')
def h(value):return escape(str(value),quote=True)
def color(score):return 'muted' if score is None else 'good' if score>=80 else 'warn' if score>=60 else 'bad'


def render(report, summary, compared, previous=None):
    rows={r['category']:r for r in report['categories']};old={r['category']:r for r in previous['categories']} if previous else {}
    score=summary['overall_score'];parts=[]
    for key,label in LABELS.items():
        r=rows[key];val=r['score'];state={'assessed':'Değerlendirildi','unassessed':'Henüz değerlendirilmedi','not-applicable':'Bu oyun için uygulanamaz'}[r['status']]
        delta=compared['deltas'].get(key)
        diff='' if delta is None else f'<span class="delta {"good" if delta>=0 else "bad"}">{"+" if delta>0 else ""}{number(delta)} puan</span>'
        baseline=f'<span class="baseline">Önce: {number(old[key]["score"])}</span>' if previous else ''
        if previous and delta is None:baseline+='<span class="baseline">Fark hesaplanmadı</span>'
        details=[]
        for c in r.get('criteria',[]):
            ev=''.join(f'<li><code>{h(e["path"])}</code><br><small>SHA-256: {h(e["sha256"])}</small></li>' for e in c['evidence'])
            details.append(f'<article class="criterion"><b>{h(c["name"])}</b><span class="tag">{"Ölçüme dayalı" if c["kind"]=="measured" else "Öznel değerlendirme"}</span><p>{h(c["observation"])}</p><p>Derece: {number(c["rating"])} / 4 · Ölçüt ağırlığı: {number(c["weight"])}</p><ul>{ev}</ul></article>')
        bar=f'<meter min="0" max="100" value="{val}" aria-label="{h(label)}">{number(val)} / 100</meter>' if val is not None else '<div class="empty-bar"></div>'
        parts.append(f'<section class="category {color(val)}"><div class="row"><h3>{h(label)}</h3><strong>{number(val)}{ " / 100" if val is not None else ""}</strong></div>{bar}<div class="meta"><span>{state} · Ağırlık {summary["weights"][key]}</span>{baseline}{diff}</div><details><summary>Ölçütler ve kanıtlar</summary><p>{h('Kanıt sunulmadı.' if r.get('reason')=='No evidence supplied' else r.get('reason', ''))}</p>{"".join(details) or "<p>Bu kategori için doğrulanmış değerlendirme yok.</p>"}</details></section>')
    recs=[]
    for rec in report['recommendations']:
        p=priority(rec)
        recs.append(f'<article class="recommendation"><span class="priority {"bad" if p=="P0" else "warn"}">{p}</span><div><h3>{h(rec["issue"])}</h3><p>{h(rec["action"])}</p><small>Etki {rec["impact"]}/5 · Efor {rec["effort"]}/5 · Risk {rec["risk"]}/5</small><p class="evidence">Kanıt: {h(rec["evidence"])}</p>{"<p>Yayın engeli: "+h(rec["blocker_reason"])+"</p>" if p=="P0" else ""}</div></article>')
    example='<div class="notice example">ÖRNEK RAPOR — Sentetik gösterim verisidir; gerçek bir oyunun ölçümü değildir.</div>' if report.get('is_example') else ''
    missing='' if summary['complete'] else '<div class="notice">Eksik değerlendirme nedeniyle toplam kalite skoru yayımlanmadı. Aşağıdaki kısmi skor yalnızca değerlendirilen alanlara aittir.</div>'
    comparison_html='<h2>Önce / sonra</h2><p>'+h(compared['reason'])+'</p>'
    if previous:
        comparison_html+=f'<p>Önceki sürüm: <b>{h(previous["build"])}</b> → Güncel sürüm: <b>{h(report["build"])}</b></p>'
    if compared.get('overall_delta') is not None:comparison_html+=f'<p class="comparison-number">Toplam değişim: {"+" if compared["overall_delta"]>0 else ""}{number(compared["overall_delta"])} puan</p>'
    score_text=number(score);ring_score=score if score is not None else 0
    coverage=number(summary['weighted_coverage'])
    css='''*{box-sizing:border-box}body{margin:0;background:#101214;color:#f2f4f6;font:16px/1.6 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}main{max-width:1120px;margin:auto;padding:48px 24px 64px}header{margin-bottom:28px}.eyebrow{color:#91a3b8;letter-spacing:.14em;font-size:12px;font-weight:700}h1{font-size:clamp(28px,5vw,44px);letter-spacing:-.04em;margin:8px 0}h2{font-size:22px;margin:0 0 16px}h3{font-size:17px;font-weight:550;margin:0}p{margin:10px 0}.sub,small,.meta{color:#b1b9c5}.card{background:#1d2126;border:1px solid #343b45;border-radius:24px;padding:30px;margin:20px 0}.hero{display:flex;align-items:center;justify-content:space-between;gap:24px}.score{font-size:72px;line-height:1.1;font-weight:650;letter-spacing:-.05em}.score small{font-size:24px;letter-spacing:0}.ring{width:148px;height:148px;border-radius:50%;background:conic-gradient(var(--tone) calc(var(--score)*1%),#343940 0);display:grid;place-items:center;flex-shrink:0}.ring div{background:#1d2126;border-radius:50%;width:120px;height:120px;display:grid;place-items:center;font-size:28px;font-weight:650}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:24px}.stat{padding:15px;background:#15191e;border-radius:12px}.stat b{display:block;font-size:22px}.stat span{font-size:13px;color:#b1b9c5}.notice{padding:14px 18px;border-left:3px solid #e4af4d;background:#302a1e;border-radius:8px;margin:16px 0}.example{border-color:#87acf9;background:#202b40}.row{display:flex;justify-content:space-between;align-items:center;gap:16px}.category{padding:20px 0;border-bottom:1px solid #343b45}.category:last-child{border-bottom:0}.good{--tone:#42bb91}.warn{--tone:#e4af4d}.bad{--tone:#ed7379}.muted{--tone:#8a96a6}.delta{color:var(--tone);font-weight:650}.meta{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:13px;margin-top:8px}meter{display:block;width:100%;height:13px;margin-top:12px;background:#343940;border:0;border-radius:8px;overflow:hidden}meter::-webkit-meter-bar{background:#343940;border:0}meter::-webkit-meter-optimum-value{background:var(--tone)}meter::-moz-meter-bar{background:var(--tone)}.empty-bar{height:10px;background:#343940;border-radius:8px;margin-top:12px}details{margin-top:12px;color:#b1b9c5;font-size:14px}summary{cursor:pointer;color:#d4dce8;padding:4px 0}summary:focus-visible{outline:2px solid #87acf9;outline-offset:4px}.criterion{padding:16px 0;border-bottom:1px solid #343b45}.tag{display:inline-block;background:#303946;color:#d5e4f7;padding:2px 8px;border-radius:6px;font-size:12px;margin-left:10px}code{font-size:12px;overflow-wrap:anywhere}li,small,.evidence{overflow-wrap:anywhere}.recommendation{display:flex;gap:18px;padding:18px 0;border-bottom:1px solid #343b45}.priority{background:#30343a;color:var(--tone);border-radius:7px;padding:3px 10px;height:fit-content;font-weight:700}.comparison-number{font-size:24px;font-weight:650}footer{color:#929caa;font-size:13px;margin-top:28px}@media(max-width:600px){main{padding:24px 14px}.card{padding:20px;border-radius:18px}.hero{align-items:flex-start}.score{font-size:52px}.ring{width:100px;height:100px}.ring div{width:80px;height:80px;font-size:22px}.stats{grid-template-columns:1fr}.row{align-items:flex-start}h3{font-size:15px}.row strong{white-space:nowrap}.meta{gap:6px 12px}}@media print{body{background:white;color:black}main{padding:0}.card{background:white;border-color:#bbb;break-inside:avoid}small,.sub,.meta,footer,details{color:#333}.ring div,.stat{background:white}.notice{background:#f5f5f5}.tag{color:black;background:#eee}}'''
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark light"><title>Oyun Kalite Raporu — {h(report['build'])}</title><style>{css}</style></head><body><main>
<header><div class="eyebrow">GAME DESIGN STUDIO · KALİTE DEĞERLENDİRMESİ</div><h1>Oyun Kalite Raporu</h1><p class="sub">Sürüm: {h(report['build'])} · Cihaz: {h(report['device'])}</p><p class="sub">Senaryo: {h(report.get('scenario','Belirtilmedi'))}</p></header>{example}{missing}
<section class="card"><div class="hero"><div><p class="sub">Toplam kalite skoru</p><div class="score">{score_text}<small>{' / 100' if score is not None else ''}</small></div><p>{'Tüm uygulanabilir kategoriler değerlendirildi.' if summary['complete'] else 'Tam değerlendirme bekleniyor.'}</p></div><div class="ring {color(score)}" style="--score:{ring_score}" role="img" aria-label="Toplam kalite skoru {h(score_text)}"><div>{score_text}</div></div></div>
<div class="stats"><div class="stat"><b>{summary['assessed']} / {summary['applicable']}</b><span>Değerlendirilen / uygulanabilir kategori</span></div><div class="stat"><b>%{coverage}</b><span>Ağırlıklı değerlendirme kapsamı</span></div><div class="stat"><b>{number(summary['assessed_score'])}</b><span>{'Değerlendirilen alanların skoru' if not summary['complete'] else 'Ağırlıklı skor'} · {h(PROFILE_LABELS[summary['profile']])}</span></div></div></section>
<section class="card"><h2>Kategori değerlendirmeleri</h2>{''.join(parts)}</section>
<section class="card">{comparison_html}</section>
<section class="card"><h2>Öncelikli iyileştirmeler</h2>{''.join(recs) or '<p>Öneri kaydedilmedi. Bu, tüm kalite kontrollerinin geçtiği anlamına gelmez.</p>'}</section>
<section class="card"><h2>Puanlama yöntemi</h2><p>{h(report.get('profile_reason',''))}. Ağırlıklar bir başlangıç önerisidir; sektör standardı veya nesnel kalite garantisi değildir.</p><p>Her ölçüt 0–4 arasında değerlendirilir. Kategori puanı = 25 × ağırlıklı ölçüt ortalaması. Toplam skor, tüm uygulanabilir kategorilerin tür ağırlıklarıyla ortalamasıdır. Uygulanamaz kategoriler gerekçeyle hariç tutulur; değerlendirilmemiş alanlar sıfır veya tam puan sayılmaz.</p><p>Yeşil: 80–100 · Sarı: 60–79,9 · Kırmızı: 0–59,9. Renkler yalnızca rapor gösterim eşikleridir. P0 yalnızca kritik ve gerekçeli yayın engellerine atanır; düşük kategori puanı tek başına P0 değildir.</p><p>Ölçüm ve öznel değerlendirme ayrımı her ölçütte görünür. Kanıt dosyalarının varlığı ve hash değerleri rapor oluşturulurken kontrol edilir; içeriklerinin doğruluğu ayrıca uzman incelemesi gerektirir.</p></section>
<footer>Bu rapor otomatik yayın onayı değildir. Ses puanı haptik doğrulaması yerine geçmez; fiziksel cihaz testi ayrıca kaydedilmelidir. Rapor çevrimdışı çalışır, dış kaynağa veri göndermez.</footer></main></body></html>'''


def save(report, root, previous=None, requested='auto', output=None):
    # Project metadata is read only; no repository rescan.
    from gds import contained,read,validate_schema
    path=contained(root,'.game-design/project.json')
    project=read(path) if path.is_file() else {'genres':[]}
    if path.is_file():validate_schema(project,'project')
    profile,reason=resolve_profile(project['genres'],requested)
    result=dict(report);result['profile_reason']=reason;summary=summarize(result,profile);compared=comparison(result,previous,summary)
    result['quality_summary']=summary;result['comparison']=compared
    if output is None:
        name=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-'+uuid.uuid4().hex[:8]
        output=contained(root,f'.game-design/reports/{name}.html')
    output=Path(output)
    if output.suffix.lower()!='.html':raise ValueError('HTML output must end in .html')
    snapshot=output.with_suffix('.json')
    if output.exists() or snapshot.exists():raise ValueError('Report output exists; choose a new versioned filename')
    html=render(result,summary,compared,previous)
    output.parent.mkdir(parents=True,exist_ok=True)
    result['html_report']=str(output.resolve())
    with snapshot.open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2,allow_nan=False)
    with output.open('x',encoding='utf-8') as f:f.write(html)
    return result
