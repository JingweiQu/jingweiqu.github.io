"""Rebuild the bilingual HTML pages with Python 3.9+ (no third-party packages)."""
from pathlib import Path
from html import escape as esc, unescape
import json, re
from src.symbols import ico,graph_art

BASE=Path(__file__).resolve().parent
OUT=BASE.parent
def data(name):
    return json.loads((BASE/'src'/f'{name}.json').read_text(encoding='utf-8'))
PAPERS=data('papers')
PUBS=data('publications')
PATENTS=data('patents')
GRANTS=data('grants')
PEOPLE=data('students')
NAV={'index':('首页','Home'),'publication':('代表成果','Publications'),'project':('论文详解','Research'),'funding':('科研项目','Grants'),'teaching':('教学工作','Teaching'),'award':('获奖情况','Awards'),'student':('学生发展','Students')}
MAIL="qujingwei@swu.edu.cn"
LAB=('空间计算与应用实验室','Spatial Computing and Applications Lab')
LAB_SHORT="SCA Lab"
URL={'swu':'http://www.swu.edu.cn/','college':'http://cis.swu.edu.cn/','scholar':'https://scholar.google.com/citations?user=rEyxTwIAAAAJ','github':'https://github.com/jingweiqu','lab':'https://github.com/swu-qjw-lab','pku':'https://www.pku.edu.cn/','temple':'https://www.temple.edu/','dept':'https://cis.temple.edu/','tang':'https://www.wict.pku.edu.cn/cpdp/kydw/ggcy/1201884cpdp1297369.htm','ling':'https://en.westlake.edu.cn/faculty/haibin-ling.html','vr':'https://ieeevr.org/2027/','speech':'https://interspeech2026.org/en-AU','nomination':'https://interspeech2026.org/en-AU/pages/program/best-student-papers','smc':'https://www.ieeesmc2026.org/'}
VENUES={'RMCD':'IJCAI 2026','LPCE':'IEEE VIS 2025 · TVCG','MPER':'ICASSP 2025','LPGT':'IEEE VIS 2024 · TVCG','AMIL':'SWU-AMIL','MIAM':'ICME 2024','EAGM':'IJCAI 2021'}
def t(zh,en):
    return zh if ZH else en
def field(rec,name=''):
    return rec[name+('Zh' if ZH else 'En')] if name else rec[LANG]
def ext(u,text):
    return f'<a href="{esc(URL.get(u,u))}" target="_blank" rel="noopener">{text}</a>'
def email(address=MAIL):
    return f'<a class="email" href="mailto:{esc(address)}">{ico("mail")}{esc(address)}</a>'
def dest(s):
    return loc+s+'.html'
def link(s,label):
    return f'<a href="{dest(s)}">{label}</a>'
def media(path,caption,small='',cls='visual',eager=False,extra='',size=''):
    alt=esc(caption)
    return f'<a class="{cls}" href="{root+path}" data-zoom aria-label="{t("放大查看","Enlarge")} {alt}" {extra}><img{size} src="{root+(small or path)}" alt="{alt}" loading="{"eager" if eager else "lazy"}" decoding="async">{ico("zoom")}</a>'
def nav():
    out=''
    for k,v in NAV.items():
        flag=' aria-current="page"' if k==page else ''
        out+=f'<a href="{dest(k)}"{flag}>{t(*v)}</a>\n'
    return out
def start(view):
    global page,root,loc,slug,other
    page='project' if '/' in view else view
    slug=view+'.html'
    root='../'*(slug.count('/')+int(ZH))
    loc='../'*slug.count('/')
    other=root+t('','ch/')+slug
def render(title,body,desc=''):
    name=t('瞿经纬','Jingwei Qu')
    school=t('西南大学','Southwest University')
    longtitle=(name+' · '+t('Jingwei Qu','瞿经纬')+' | '+school) if page=='index' else title+' | '+name+' · '+school
    htmlLang=t('zh-CN','en')
    altLang=t('en','zh-CN')
    content=f'''<!doctype html>
<html lang="{htmlLang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(longtitle)}</title>
<meta name="description" content="{esc(desc or longtitle)}">
<link rel="alternate" hreflang="{altLang}" href="{other}">
<link rel="icon" href="{root}images/swu.ico">
<link rel="apple-touch-icon" href="{root}images/swu.png">
<link rel="stylesheet" href="{root}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
<script src="{root}assets/site.js" defer></script>
</head>
<body>
<a href="#main" class="skip">{t("跳到正文","Skip to content")}</a>
<header class="mast" id="top">
 <div class="wrap bar">
  <a class="brand" href="{dest('index')}"><img src="{root}images/seal.png" width="43" height="43" alt=""><span>{school}</span></a>
  <nav id="primary" aria-label="{t("主导航","Main navigation")}">{nav()}</nav>
  <a class="language" href="{other}" lang="{altLang}" hreflang="{altLang}" aria-label="{t('Switch to English','切换到中文')}">{ico("globe")}{t("English","中文")}</a>
  <button class="menu" type="button" aria-controls="primary" aria-expanded="false" aria-label="{t('导航菜单','Navigation menu')}">{ico('menu')}{ico('close')}</button>
 </div>
</header>
<main id="main">{body}</main>
<footer class="foot">
 <div class="wrap footin"><span>© {name} · {school}{t("　版权所有，保留所有权利。"," · All rights reserved.")}</span>
 <a href="#top" data-top>{t("返回顶部","Back to top")}</a></div>
</footer>
<dialog id="lightbox" aria-label="{t('图片预览','Image preview')}"><div class="viewer"><a target="_blank" rel="noopener">{t("查看原图","Open full image")}</a><button autofocus type="button" aria-label="{t("关闭","Close")}">{ico("close")}</button></div><img alt=""></dialog>
</body>
</html>'''
    path=OUT/('ch' if ZH else '')/slug
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(content,encoding='utf-8')
def intro(title,subtitle='',extra=''):
    return f'<header class="innerhead"><div class="wrap"><h1>{title}</h1>{("<p>"+subtitle+"</p>") if subtitle else ""}{extra}</div></header>'
def panel(code,title,content):
    return f'<section id="{code}" class="panel"><h2>{title}</h2><div class="entries">{content}</div></section>'
def inner(title,content,subtitle='',extra=''):
    return intro(title,subtitle,extra)+f'<div class="wrap inner">{content}</div>'
def heading(title):
    return f'<h2 class="sectiontitle">{title}</h2>'
def news():
    def pdf(slug,label):
        return ext(root+'publication/'+slug+'.pdf',label)
    a=ext('vr','IEEE VR 2027')
    b=pdf('Interspeech-2026',t('语句重音检测','sentence stress detection'))
    c=ext('nomination',t('Interspeech 2026 最佳学生论文奖','Best Student Paper Award at Interspeech 2026'))
    d=pdf('SMC-2026a',t('青少年特发性脊柱侧弯','adolescent idiopathic scoliosis'))
    e=pdf('SMC-2026b',t('课堂行为识别','classroom behavior recognition'))
    f=ext('smc','IEEE SMC 2026')
    g=ext('speech','Interspeech 2026')
    rows=[('12',t(f'关于动态注记布局的论文获 {a} 条件接收。',f'{a} conditionally accepted our paper on dynamic label placement.')),
          ('08',t(f'关于{b}的论文获 {c}提名。',f'Our paper on {b} was nominated for the {c}.')),
          ('06',t(f'关于{d}和{e}的两篇论文获 {f} 接收。',f'{f} accepted two papers on {d} and {e}.')),
          ('06',t(f'关于{b}的论文获 {g} 接收。',f'{g} accepted our paper on {b}.'))]
    return ''.join(f'<li id="news-{i}"><time datetime="2026-{m}">{t("2026 年 "+str(int(m))+" 月",{"12":"Dec","08":"Aug","06":"Jun"}[m]+" 2026")}</time><div>{s}</div></li>' for i,(m,s) in enumerate(rows))
def join_title():
    return t(LAB_SHORT+" 招生信息","Join "+LAB_SHORT)

def home():
    portrait=media('images/qujingwei_big.jpg','瞿经纬 · Jingwei Qu','images/portrait.webp','portrait',True)
    lab_name=t(*LAB)+t(f'（{LAB_SHORT}）',f' ({LAB_SHORT})')
    lab_display=lab_name.replace(LAB_SHORT,LAB_SHORT.replace(' ','&nbsp;'))
    lab_link=ext('lab',lab_display)
    lab_github=f'<a href="{URL["lab"]}" target="_blank" rel="noopener" aria-label="{LAB_SHORT} GitHub" title="{LAB_SHORT} GitHub">{ico("team")}<span>{LAB_SHORT}<span class="gh-label"> GitHub</span></span></a>'
    social=ext('scholar',ico('cap')+t('谷歌学术','Google Scholar'))+ext('github',ico('github')+'GitHub')+lab_github
    uni=ext('swu',t('西南大学','Southwest University'))
    college=ext('college',t('计算机与信息科学学院　软件学院','College of Computer and Information Science, College of Software'))
    affiliation=uni+'<br>'+college if ZH else college+'<br>'+uni
    profile=f'''<div class="hero"><div class="wrap profile">
    {portrait}
    <div class="identity"><h1>{t("瞿经纬","Jingwei Qu")} <span lang="{t('en','zh-CN')}">{t("Jingwei Qu","瞿经纬")}</span></h1>
    <p class="role">{t("副教授","Associate Professor")}</p></div>
    <div class="affil"><p>{affiliation}</p>{email()}</div><div class="social">{social}</div>
    </div></div>'''
    pku=ext('pku',t('北京大学','Peking University'))
    tang=ext('tang',t('汤帜','Zhi Tang'))
    ling=ext('ling',t('凌海滨','Haibin Ling'))
    temple=ext('temple',t('天普大学','Temple University'))
    dept=ext('dept',t('计算机与信息科学系','Department of Computer and Information Sciences'))
    # Conditional acceptances remain visible in the list but do not count toward the bio.
    published=[p for p in PUBS if not p.get("conditional")]
    total=len(published)
    ranked=sum(p.get("ccf") in ("A","B") for p in published)
    def lead(p):
        line=p["authors"]["en"]
        return line.startswith("<b>Jingwei Qu</b>") or any("Jingwei Qu</b><sup>"+mark in line for mark in ("*","‡"))
    first_or_corr=sum(lead(p) for p in published)
    pub_link=link("publication",t(f"论文 {total} 篇",f"{total} papers"))
    grants=sum(p["granted"] for p in PATENTS)
    bio=t(
        f'<p>瞿经纬，博士，西南大学计算机与信息科学学院副教授。'
        f'2014 年和 2022 年分别获{pku}计算机科学与技术专业学士学位和计算机应用技术专业博士学位，博士生导师为{tang}研究员。'
        f'2018 年 9 月至 2019 年 9 月，公派赴美国{temple}{dept}联合培养，师从{ling}教授。2022 年 7 月加入西南大学。'
        f'近年来，在 TVCG、IEEE VIS、IJCAI 等国际期刊与会议发表{pub_link}，其中第一作者或通讯作者论文 {first_or_corr} 篇，CCF A、B 类论文 {ranked} 篇。'
        f'获授权中国发明专利 {grants} 项，担任 <a href="#service">TPAMI、TVCG、PR</a> 等期刊审稿人。</p>',
        f'<p>Jingwei Qu is an associate professor in the College of Computer and Information Science at Southwest University, China. He joined the university in July 2022. '
        f'He earned his B.S. in Computer Science and Technology in 2014 and his Ph.D. in Computer Application Technology in 2022, both from {pku}. His doctoral advisor was Professor {tang}. '
        f'From September 2018 to September 2019, he pursued government-sponsored joint doctoral training in the {dept} at {temple}, where he worked with Professor {ling}. '
        f'He has published {pub_link} in venues including TVCG, IEEE VIS and IJCAI. He is first or corresponding author on {first_or_corr} of them, and {ranked} are in CCF A or B venues. '
        f'He holds {"three" if grants==3 else grants} Chinese invention patents and reviews for <a href="#service">TPAMI, TVCG and PR</a>.</p>')
    areas=''.join('<span>'+ico(k)+v+'</span>' for k,v in [('vis',t('可视化','Visualization')),('edu',t('智慧教育','AI in Education')),('graph',t('图学习','Graph Learning'))])
    about=f'''<div class="wrap homegrid">
    <section id="biography">{heading(t('个人简介','Biography'))}{bio}
    <h3>{t('研究方向','Research Interests')}</h3><div class="areas">{areas}</div></section>
    <section id="news">{heading(t('最新动态','Latest News'))}<ul class="news">{news()}</ul></section></div>'''
    students_link=f'<a href="{dest("student")}#current">{t("组内在读研究生","our current graduate students")}</a>'
    invite=t(
        f'欢迎对科研有热情、愿意持续投入的研究生和本科生加入{lab_link}。'
        '组内已有多名研究生和本科生在国际期刊和会议上发表了高质量论文。扎实的科研训练和出色的研究成果，有助于研究生争取理想的实习和工作机会，也能为本科生进一步深造打下基础。'
        f'如果你有意加入，欢迎来信介绍自己的研究兴趣。你也可以直接联系{students_link}，了解他们的研究课题和日常科研生活。',
        f'Graduate and undergraduate students with a passion for research are welcome to join the {lab_link}. '
        'Students at both levels have published their work in leading journals and at international conferences. Research experience and strong publications can help graduate students find rewarding internships and jobs, and help undergraduates prepare for graduate study. '
        f'If you’d like to join us, please email me about your research interests. You can also contact {students_link} to ask about their projects and day-to-day life in the lab.')
    join=f"""<section class="wrap join" id="join"><div><h2>{t('招生信息','Join Our Group')}</h2>{email()}</div><p>{invite}</p></section>"""
    picks=''.join(project_card(k) for k in ['RMCD','LPCE','LPGT'])
    featured=f'''<section class="wrap highlights" id="highlights"><div class="titlebar">{heading(t('研究精选','Research Highlights'))}{link('project',t('全部论文详解','All research highlights'))}</div><div class="cards">{picks}</div></section>'''
    render('',profile+about+join+featured+service(),t('瞿经纬，西南大学计算机与信息科学学院副教授，研究方向包括可视化、智慧教育和图学习。','Jingwei Qu is an associate professor at Southwest University. His research interests include visualization, AI in education and graph learning.'))


def project_card(key):
    p=PAPERS[key]
    v=VENUES[key] if key!='AMIL' else t('数据集 · v1.0 / v2.0','Dataset · v1.0 / v2.0')
    return f'''<a class="card" id="{key}" href="{loc}project/{key}/index.html">
    <div class="cover"><img loading="lazy" alt="" src="{root+p['thumb']}"></div>
    <span>{v}</span><h3>{esc(p["title"])}</h3></a>'''
def research():
    title=t('论文与数据集详解','Research Highlights')
    cards=''.join(project_card(k) for k in PAPERS)
    render(title,inner(title,f'<div class="cards">{cards}</div>'))
def resources(links):
    names={'PDF':('pdf','PDF'),'Code':('code',t('代码','Code')),'Paper':('link',t('论文','Paper')),'Project':('book',t('论文详解','Details')),'Data':('link',t('数据集','Data'))}
    out=[]
    for k,v in links.items():
        icon,label=names.get(k,('link',k))
        if k=='Paper' and v.startswith('https://doi.org/'):label='DOI'
        label=ico(icon)+label
        if k=='Project':out.append(f'<a href="{loc+v}">{label}</a>')
        else:out.append(ext(v if '://' in v else root+v,label))
    return '<div class="resources">'+''.join(out)+'</div>' if out else ''
def detail(k,p):
    title=p['title']
    heading_text=esc(title) if k!='AMIL' else t('SWU-AMIL 数据集',title)
    authors=''.join(f'<p>{s}</p>' for s in p['meta'][LANG])
    a=f'''<article class="wrap detail"><header class="paperhead">
    <div class="eyebrow">{link("project",t("论文详解","Research"))} <span> / </span> {VENUES[k]}</div>
    <h1>{heading_text}</h1><div class="authors">{authors}</div>{resources(p["links"])}</header>'''
    caption=k
    n=0
    for i,e in enumerate(p['elements']):
        if e['type']=='heading':
            caption=re.sub('<[^>]+>','',field(e))
            a+=f'<h2 id="section-{i}">{field(e)}</h2>'
        elif e['type']=='text':
            a+=f'<p class="{"summary" if i<2 else "caption"}">{field(e)}</p>'
        else:
            n+=1
            w,h=e.get('size',(0,0))
            size=f' width="{w}" height="{h}"' if w and h else ''
            a+=media(e['file'],caption,size=size,extra=f'style="--w:{e["width"]}" id="figure-{n}"')
    bib=esc(unescape(p["bib"]).replace(' & ',' \\& '))
    a+=f'''<div class="bib"><button type="button" data-copy>{ico("copy")}<span>{t('复制 BibTeX','Copy BibTeX')}</span></button><pre><code>{bib}</code></pre></div>
    <p class="contact">{t("如有疑问，欢迎联系瞿经纬。","For questions, please contact Jingwei Qu.")} {email()}</p></article>'''
    render(title,a)
def groupby(records,key='year'):
    d={}
    for r in records:d.setdefault(r[key],[]).append(r)
    return d
def venue_line(v, kind, year, conditional=False, links=None):
    """Year belongs to the conference label. Journal details stay in BibTeX."""
    full=esc(unescape(v['venueFull']))
    abbr=(v.get('venue') or '').strip()
    label=t('会议','Conference') if kind=='conference' else t('期刊','Journal')
    if links and kind=='conference' and not ZH and len(links)>1:
        label='<span class="wide-kind">Conference</span><abbr class="small-kind" title="Conference">Conf.</abbr>'
    date=f', {year}' if kind=='conference' else ''
    suffix=f' <span class="short">({esc(abbr)}){date}</span>' if abbr else date
    cite=f'<span class="cite" lang="en">{full}{suffix}</span>'
    levels=[label]
    for system,key in [('CCF','ccf'),('TH-CPL','th')]:
        if v.get(key): levels.append(f'{system} {esc(v[key])}')
    badges='<span class="ranks">'+''.join(f'<span>{x}</span>' for x in levels)+'</span>'
    pending='<span class="pending">'+t('条件接收','Conditionally accepted')+'</span>' if conditional else ''
    return f'<div class="venue-line">{cite}<div class="pubinfo">{badges}{pending}{resources(links or {})}</div></div>'

def pubrow(p):
    year=p['year']
    kind=p['type']
    venues=[(p,kind)]
    if p.get('conference'):
        venues.append((p['conference'],'conference'))
    # A single venue puts its ratings and links together on a new line.
    # Paired venues each keep their own ratings and share a final links row.
    paired=len(venues)>1
    lines=''.join(venue_line(v,k,year,p.get('conditional') and i==0,
                             None if paired else p['links']) for i,(v,k) in enumerate(venues))
    shared=resources(p['links']) if paired else ''
    kinds=' '.join(k for _,k in venues)
    author=p['authors'][LANG].replace(', ', '，') if ZH else p['authors'][LANG].replace('Jingwei Qu','Jingwei&nbsp;Qu')
    if ZH:
        author=re.sub(r'（(\d{4}) 级）',r'（\1&nbsp;级）',author)
    also=esc(unescape(re.sub('<[^>]+>','',p['authors'][t('en','zh')])))
    fig=media(p['figure'],p['title'],p['thumb'],'preview')
    return f'''<article class="pub" id="paper-{p["id"]}" data-authors="{also}" data-kind="{kinds}">
    {fig}<div><h3>{esc(p["title"])}</h3><p class="by">{author}</p>
    <div class="venues{" single" if not paired else ""}">{lines}</div>{shared}</div></article>'''
def patents():
    items=[]
    for p in PATENTS:
        granted=p['granted']
        date=p['date']
        if granted:
            status=t('已授权','Granted')
            dates=t(f'授权日 {date}',f'Granted on {date}')
            code=t('中国发明专利号','Chinese patent no.')
        else:
            status=t('已受理 · 实质审查中','Filed · Under substantive examination')
            dates=t(f'{date} 申请并受理，{p["review"]} 公布并进入实质审查',f'Filed and accepted on {date}. Published and entered substantive examination on {p["review"]}')
            code=t('中国发明专利申请号','Chinese patent application no.')
        name=t('瞿经纬','Jingwei Qu')
        authors=field(p,'authors').replace(name,'<b>'+name+'</b>')
        ident=p["no"].replace(".","-")
        badge="granted" if granted else "pending"
        items.append(f"""<li class="patent" id="patent-{ident}"><strong>{field(p)}</strong> <span class="{badge}">{status}</span>
        <div>{authors} · {code} <span class="number">{p['no']}</span> · {dates}</div></li>""")
    return f'<section class="patents" id="patents">{heading(t("发明专利","Invention Patents"))}<ol>{"".join(items)}</ol></section>'
def publications():
    title=t('代表成果','Publications & Patents')
    scholar=ext('scholar',ico('cap')+t('谷歌学术','Google Scholar'))
    jump=f'''<div class="quick"><a href="#papers">{t('代表论文','Selected Papers')}</a><a href="#patents">{t('发明专利','Patents')}</a>{scholar}</div>'''
    groups=groupby(PUBS)
    years=''.join(f'<a href="#year-{y}">{y}</a>' for y in sorted(groups,reverse=True))
    yrlist='<nav class="years" aria-label="'+t('论文年份','Publication years')+'">'+years+'</nav>'
    label=t("搜索论文、作者或会议期刊","Search by title, author or venue")
    inp=f'''<div class="filters"><label class="query">{ico("search")}<input type="search" aria-label="{label}" placeholder="{label}" id="search"></label>
    <div class="kinds" role="group" aria-label="{t("论文类型","Publication type")}">
    <button type="button" data-filter="all" aria-pressed="true">{t("全部","All")}</button><button type="button" data-filter="journal" aria-pressed="false">{t("期刊","Journals")}</button>
    <button type="button" data-filter="conference" aria-pressed="false">{t("会议","Conferences")}</button></div></div>'''
    key=t('* 通讯作者　† 本科生（入学年份）　‡ 共同第一作者','* Corresponding author　† Undergraduate (entry year)　‡ Equal contribution')
    note=t('CCF 分级以论文发表时适用的目录为准，TH-CPL 采用 2019 年版。','CCF ratings follow the edition in effect at the time of publication. TH-CPL ratings use the 2019 edition.')
    introtext=f'<div class="pubnote"><p>{key}</p><p>{note}</p></div>'
    listing=''
    for y in sorted(groups,reverse=True):
        listing+=f'<section class="year" id="year-{y}"><h2>{y}</h2><div>'+''.join(pubrow(p) for p in groups[y])+'</div></section>'
    notice=t('以上论文旨在及时传播学术和技术成果，仅供个人学习或课堂使用。版权及相关权利归作者和其他版权所有者所有。','These papers are provided for timely dissemination of scholarly and technical work and for personal or classroom use only. The authors and other copyright holders retain all rights.')
    state=f'''<p role="status" aria-live="polite" id="result"></p><button type="button" id="reset" hidden>{t("清除筛选","Clear filters")}</button>'''
    body=f'''<section id="papers">{heading(t("代表论文","Selected Papers"))}{introtext}{inp}{yrlist}{state}{listing}<p class="notice">{notice}</p></section>'''+patents()
    render(title,inner(title,body,extra=jump))


def row(title,sub='',date='',badge='',cls=''):
    return f'''<div class="row {cls}"><div class="desc"><h3>{title}</h3>{('<p>'+sub+'</p>') if sub else ''}</div>
    {('<span class="badge">'+badge+'</span>') if badge else ''}{('<span class="date">'+date+'</span>') if date else ''}</div>'''
def funding():
    title=t('基金与科研项目','Grants & Projects')
    out=''
    for k,h in [('research',t('科研基金与项目','Research Grants')),('industry',t('横向项目','Industry Projects'))]:
        items=''
        for g in GRANTS:
            if g['group']!=k:continue
            items+=row(field(g),field(g,'source'),g['dates'],t('主持','Principal investigator') if g['pi'] else t('参与','Participant'))
        out+=panel(k,h,items)
    render(title,inner(title,out))
def teaching():
    title=t('教学工作','Teaching')
    sem=[
        ('编译原理','Principles of Compilers','2026–2027 学年第一学期、2025–2026 学年第一学期、2023–2024 学年第二学期、2022–2023 学年第二学期（助教）','Fall 2026, Fall 2025, Spring 2024, Spring 2023 (teaching assistant)'),
        ('计算机网络','Computer Networks','2026–2027 学年第一学期、2025–2026 学年第一学期、2022–2023 学年第一学期（助教）','Fall 2026, Fall 2025, Fall 2022 (teaching assistant)'),
        ('专业导论','Introduction to Computer Science','2026–2027 学年第一学期、2025–2026 学年第一学期、2024–2025 学年第一学期','Fall 2026, Fall 2025, Fall 2024'),
        ('工程伦理与职业道德','Engineering Ethics and Professional Conduct','2024–2025 学年第二学期','Spring 2025')]
    out=panel('courses',t('本科教学','Undergraduate Courses'),''.join(row(t(a,b),t(c,d)) for a,b,c,d in sem))
    out+=panel('curriculum',t('课程建设','Course Development'),
        row(t('交互式媒体原理','Principles of Interactive Media'),t('重庆市高校一流本科课程（线下课程）','Chongqing First-Class Undergraduate Course · In person'),badge=t('骨干','Core team member'))+
        row(t('计算机网络','Computer Networks'),t('重庆市高校一流本科课程（线上线下混合式课程）','Chongqing First-Class Undergraduate Course · Blended learning'),badge=t('骨干','Core team member')))
    out+=panel('reform',t('教改项目','Teaching Reform'),
        row(t('新工科背景下“教赛产需”协同育人模式研究','Integrating Teaching, Competitions, Industry and Workforce Needs in Emerging Engineering Education'),t('重庆市一般教改项目','Chongqing General Teaching Reform Project'),'2024',t('参与','Participant')))
    out+=panel('microlecture',t('教学获奖','Teaching Award'),microlecture())
    render(title,inner(title,out,t('西南大学计算机与信息科学学院 软件学院','College of Computer and Information Science, College of Software, Southwest University')))
def microlecture():
    return row(t('重庆市本科高校微课教学比赛一等奖','First Prize, Chongqing Undergraduate Microlecture Teaching Competition'),
        t('《众目睽睽之下的密语——Diffie-Hellman 密钥交换协议》<br>杨照芳、陶丽、<b>瞿经纬</b>','Secrets in Plain Sight — The Diffie-Hellman Key Exchange Protocol<br>Zhaofang Yang, Li Tao, <b>Jingwei Qu</b>'),'2026','', 'micro')
def awards():
    title=t('获奖情况','Honors & Awards')
    groups=groupby(PEOPLE['awards'],'level')
    out=panel('teaching-award',t('教学获奖','Teaching Award'),microlecture())
    personal=''
    for a in groups['personal']:
        year=a['year']
        d=year+(' 学年度' if '–' in year else ' 年') if ZH else year.replace('、',', ')+(' academic year' if '–' in year else '')
        personal+=row(field(a),date=d)
    out+=panel('personal',t('个人荣誉','Individual Honors'),personal)
    out+=panel('class-award',t('班级荣誉','Class Honor'),row(t('西南大学先进班集体','Outstanding Class Collective, Southwest University'),date=t('2023–2024 学年','2023–2024 academic year')))
    def blocks(records,competition):
        r=''
        for y,arr in groupby(records).items():
            inner=''
            for k,items in groupby(arr,'level').items():
                if competition:
                    level=t('研究生','Graduate students') if k=='graduate' else t('本科生','Undergraduates')
                    inner+=f'<h4>{level}</h4>'
                inner+='<ul>'+''.join(f'<li>{field(a)}</li>' for a in items)+'</ul>'
            r+=f'<div class="cohort"><h3>{y}</h3><div>{inner}</div></div>'
        return r
    out+=panel('competitions',t('指导学生竞赛获奖','Student Competition Awards'),blocks([a for a in PEOPLE['awards'] if a['level'] in ('graduate','undergraduate')],True))
    out+=panel('theses',t('指导学生毕设获奖','Undergraduate Thesis Awards'),blocks(groups['thesis'],False))
    render(title,inner(title,out,extra=f'<div class="quick"><a href="#personal">{t("个人荣誉","Individual honors")}</a><a href="#competitions">{t("学生竞赛","Competitions")}</a><a href="#theses">{t("毕业论文","Theses")}</a></div>'))
def students():
    title=t('学生发展','Students')
    c=''
    for year,arr in groupby(PEOPLE['current']).items():
        people=''
        for a in arr:
            mail=email(a['email']) if a.get('email') else ''
            area=a.get('areaZh' if ZH else 'areaEn', '')
            people+=f'<li><b>{esc(field(a))}</b><span class="topic">{esc(area)}</span>{mail}</li>'
        c+=f'<div class="cohort"><h3>{t(year+" 级",year+" cohort")}</h3><ul class="people">{people}</ul></div>'
    out=panel('current',t('在读研究生','Current Graduate Students'),c)
    c=''
    for year,arr in groupby(PEOPLE['alumni']).items():
        people=''
        for a in arr:
            nm,major,place=re.split('[（）]',a['zh'],maxsplit=2) if ZH else re.match(r'([^(]+) \((.+?)\) — (.+)',a['en']).groups()
            people+=f'<li><div><b>{nm}</b><span>{major}</span></div><div>{place}</div></li>'
        c+=f'<div class="cohort"><h3>{t(year+" 届","Class of "+year)}</h3><ul class="paths">{people}</ul></div>'
    out+=panel('undergraduate',t('本科生去向','Undergraduate Destinations'),c)
    extra=f"""<div class="quick"><a href="{dest('index')}#join">{join_title()}</a>{ext('lab',ico('github')+LAB_SHORT+' GitHub')}{email()}</div>"""
    render(title,inner(title,out,extra=extra))
def service():
    title=t('学术服务','Academic Service')
    journals=[('TPAMI','IEEE Transactions on Pattern Analysis and Machine Intelligence'),('TVCG','IEEE Transactions on Visualization and Computer Graphics'),('PR','Pattern Recognition')]
    memberships=[('CCF',t('中国计算机学会','China Computer Federation')),('CSIG',t('中国图象图形学学会','China Society of Image and Graphics')),('IEEE',t('电气与电子工程师学会','Institute of Electrical and Electronics Engineers'))]
    def service_list(anchor,label,entries):
        def item(abbr,full):
            # Keep the last word with the abbreviation on narrow screens.
            suffix=f'（{abbr}）' if ZH and anchor=='membership' else f'&nbsp;({abbr})'
            return f'<li>{full}<span class="short">{suffix}</span></li>'
        rows=''.join(item(abbr,full) for abbr,full in entries)
        return f'<div id="{anchor}"><h3>{label}</h3><ul>{rows}</ul></div>'
    reviews=service_list('review',t('期刊审稿','Journal Reviewer'),journals)
    members=service_list('membership',t('学术组织会员','Professional Memberships'),memberships)
    return f'<section id="service" class="wrap academic">{heading(title)}<div class="service-columns">{reviews}{members}</div></section>'

if __name__=='__main__':
    (OUT/'assets/network.svg').write_text(graph_art(),encoding='utf-8')
    for LANG in ('zh','en'):
        ZH=LANG=='zh'
        for key,func in zip(NAV,[home,publications,research,funding,teaching,awards,students]):
            start(key)
            func()
        for k,p in PAPERS.items():
            start('project/'+k+'/index')
            detail(k,p)
    print('Generated',2*(len(NAV)+len(PAPERS)),'pages.')

