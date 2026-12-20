#!/usr/bin/env python3
"""Builds the portfolio pages from data/*.json.

    python build.py      ->  index.html (English) and ar.html (Arabic, right-to-left)

Edit the JSON files in data/ (or the small UI_TEXT / extra lists below), then run this again.
"""
import json, html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
def J(name): return json.load(open(os.path.join(HERE, 'data', name), encoding='utf-8'))
def e(s): return html.escape(s or '', quote=True)
def img(path):
    """Content files point at media/...; the site keeps one flat copy in assets/img/."""
    if not path: return None
    stem = os.path.splitext(os.path.basename(path))[0]
    for ext in ('.jpg', '.png', '.webp'):
        if os.path.exists(os.path.join(HERE, 'assets/img', stem + ext)): return 'assets/img/' + stem + ext
    return None

profile, about, timeline, edu, skills = J('profile.json'), J('about.json'), J('timeline.json'), J('education.json'), J('skills.json')
projects, ach, awards = J('projects.json'), J('achievements.json'), J('awards.json')
speaking, media, work, pubs = J('speaking.json'), J('media-coverage.json'), J('workshops.json'), J('publications.json')

# ---------------- words that are not in the content files ----------------
UI_TEXT = {
 'en': dict(title='Abdulazez Al Amim — Director of IT & Digital Solutions, National Library and Archives (UAE)',
            desc='Portfolio of Abdulazez Al Amim: IT leadership, digital transformation and AI at the National Library and Archives, UAE.',
            skip='Skip to content', menu='Menu', search='Search', other='العربية', other_href='ar.html', other_lang='ar',
            nav=['About', 'Experience', 'Skills', 'Awards', 'Insights', 'Workshops', 'Speaking', 'Projects', 'Achievements', 'Contact'],
            h1=['Abdulazez', 'Al Amim'], badge='ISO/IEC 27001 certified',
            s_about=('About', 'Who he is'), s_exp=('Leadership experience', '2009 to today'), s_skills=('Skills & education', 'What he brings'),
            s_awards=('Awards & recognition', '{p} personal · {i} for the institution'), s_work=('Workshops & training', '{n} workshops · {t} participants · 2026'),
            s_speak=('Speaking & media', '{n} events · {m} media appearances'), s_proj=('Projects & digital transformation', '{n} systems · {g} families'),
            s_ach=('Key achievements', 'What changed because he was there'), s_ins=('Insights & publications', '{n} publications · 2025–2026'),
            s_gal=('Gallery', '{n} photos'), s_blog=('Blog', 'First posts in preparation'), s_contact=('Contact', 'Get in touch'),
            caption='On stage at NLA IT Expo 2026, Abu Dhabi', facts=['Role', 'Institution', 'Also', 'Based in', 'Languages'],
            role_short='Director, IT & Digital Solutions', also='Chair, AI & Digital Transformation Committee, ELIA · Member, Digital Transformation Committee, AFLI',
            roles_hint='Roles in detail — tap to open', lead='Leadership', tech='Technology', education='Education',
            personal='Personal', inst='For the institution', noms='Nominations', nom='Nomination', inst_head="For the institution, under his department's work",
            participants='participants', practised='What you practised', handson='Two days, hands-on', invite='Invite him to train your team',
            in_media='In the media', lang_ar='Arabic', lang_en='English', read='Read the article', watch='Watch on YouTube', book='Buy from ELIA', cover='Cover of the Arabic edition', soon='Coming soon',
            contact_h='Recruiters, workshop organisers and partners are welcome to get in touch.', website='Website',
            footer='© 2026 Abdulazez Al Amim', night='Night mode', pal_ph='Search sections and projects…', pal_sec='Section', pal_proj='Project', close='Close'),
 'ar': dict(title='عبدالعزيز سالم العميم — مدير إدارة تقنية المعلومات والحلول الرقمية، الأرشيف والمكتبة الوطنية',
            desc='الملف التعريفي لعبدالعزيز سالم العميم: قيادة تقنية المعلومات والتحول الرقمي والذكاء الاصطناعي في الأرشيف والمكتبة الوطنية.',
            skip='انتقل إلى المحتوى', menu='القائمة', search='بحث', other='English', other_href='index.html', other_lang='en',
            nav=['نبذة', 'الخبرات', 'المهارات', 'الجوائز', 'المقالات', 'ورش العمل', 'المشاركات', 'المشاريع', 'الإنجازات', 'التواصل'],
            h1=['عبدالعزيز سالم', 'العميم'], badge='اعتماد ISO/IEC 27001',
            s_about=('نبذة', 'من هو'), s_exp=('الخبرات القيادية', 'من 2009 حتى اليوم'), s_skills=('المهارات والتعليم', 'ما يقدّمه'),
            s_awards=('الجوائز والتكريمات', '{p} · {i} للمؤسسة'), s_work=('ورش العمل والتدريب', '{n} ورش · {t} مشاركًا · 2026'),
            s_speak=('المشاركات والإعلام', '{n} فعاليات · {m}'), s_proj=('المشاريع والتحول الرقمي', '{n} نظامًا · {g} مجموعات'),
            s_ach=('أبرز الإنجازات', 'ما الذي تغيّر بوجوده'), s_ins=('المقالات والمنشورات', '{n} منشورات · 2025–2026'),
            s_gal=('معرض الصور', '{n} صور'), s_blog=('المدونة', 'أولى التدوينات قيد الإعداد'), s_contact=('التواصل', 'تواصل معه'),
            caption='على المنصة في معرض NLA IT Expo 2026، أبوظبي', facts=['الدور', 'المؤسسة', 'أيضًا', 'المقر', 'اللغات'],
            role_short='مدير إدارة تقنية المعلومات والحلول الرقمية', also='رئيس لجنة الذكاء الاصطناعي والتحول الرقمي، جمعية المكتبات والمعلومات الإماراتية؛ وعضو لجنة التحول الرقمي، الاتحاد العربي للمكتبات والمعلومات',
            roles_hint='تفاصيل الأدوار — اضغط للفتح', lead='القيادة', tech='التقنية', education='التعليم',
            personal='شخصية', inst='للمؤسسة', noms='الترشيحات', nom='ترشيح', inst_head='للمؤسسة، ضمن أعمال إدارته',
            participants='مشاركًا', practised='ما تدرّبتم عليه', handson='يومان من التطبيق العملي', invite='ادعُه لتدريب فريقك',
            in_media='في الإعلام', lang_ar='بالعربية', lang_en='بالإنجليزية', read='اقرأ المقال', watch='شاهد على يوتيوب', book='شراء الكتاب من الجمعية', cover='غلاف الطبعة العربية', soon='قريبًا',
            contact_h='يرحّب بتواصل جهات التوظيف ومنظّمي ورش العمل والشركاء.', website='الموقع الإلكتروني',
            footer='© 2026 عبدالعزيز سالم العميم', night='الوضع الليلي', pal_ph='ابحث في الأقسام والمشاريع…', pal_sec='قسم', pal_proj='مشروع', close='إغلاق'),
}
# ---------------- contact form ----------------
# Messages are delivered by Web3Forms to the address the access key was created with.
# Paste the key here. While it is empty, nothing is sent.
FORM_ACCESS_KEY = '4e9854e8-5359-4c5e-b101-2b5136dd8361'
FORM_ENDPOINT = 'https://api.web3forms.com/submit'
FORM_TEXT = {
 'en': dict(q='Let\'s connect', name='Your name', email='Your email', message='Message', send='Send message', sending='Sending…',
            ok='Thank you for reaching out. It\'s a pleasure to hear from you, and we wish you a wonderful day.', fail='Sorry, the message was not sent. Please try again or use LinkedIn.',
            off='Preview only: sending is not connected yet.', note='Your details are used only to reply to you.'),
 'ar': dict(q='لنتواصل', name='الاسم', email='البريد الإلكتروني', message='الرسالة', send='إرسال الرسالة', sending='جارٍ الإرسال…',
            ok='شكرًا لتواصلكم. سعدنا برسالتكم، ونتمنى لكم يومًا سعيدًا.', fail='عذرًا، لم تُرسل الرسالة. حاول مرة أخرى أو تواصل عبر LinkedIn.',
            off='للمعاينة فقط: لم يتم ربط الإرسال بعد.', note='تُستخدم بياناتك للرد عليك فقط.'),
}
# key, (English, Arabic) label, extra fields as (name, input type, English, Arabic)
FORM_TOPICS = [
 ('Workshop invitation', ('Invite to a workshop', 'دعوة لورشة عمل'), [('organisation', 'text', 'Organisation', 'الجهة'), ('preferred_date', 'date', 'Preferred date', 'التاريخ المقترح'), ('participants', 'number', 'Number of participants', 'عدد المشاركين')]),
 ('Speaking or media', ('Speaking or media', 'مشاركة أو إعلام'), [('event', 'text', 'Event or media outlet', 'الفعالية أو الوسيلة الإعلامية'), ('event_date', 'date', 'Date', 'التاريخ')]),
 ('Career opportunity', ('Career opportunity', 'فرصة مهنية'), [('company', 'text', 'Company', 'الشركة'), ('role', 'text', 'Role', 'المنصب')]),
 ('Partnership', ('Partnership', 'شراكة'), [('organisation', 'text', 'Organisation', 'الجهة')]),
]

def contact_form(L):
    F = FORM_TEXT[L]; i = 1 if L == 'ar' else 0
    def field(name, kind, label, extra=''):
        return f'<label class="field"><span class="lbl">{e(label)}</span><input type="{kind}" name="{name}"{extra}></label>'
    chips = ''.join(f'<label class="pick"><input type="radio" name="topic" value="{e(k)}"{" checked" if n == 0 else ""}><span class="chip">{e(lbl[i])}</span></label>' for n, (k, lbl, _) in enumerate(FORM_TOPICS))
    groups = ''.join(f'<fieldset class="row" data-topic="{e(k)}"{"" if n == 0 else " hidden disabled"}>' + ''.join(field(f[0], f[1], f[2 + i], ' min="1"' if f[1] == 'number' else ' maxlength="150"') for f in fs) + '</fieldset>' for n, (k, _, fs) in enumerate(FORM_TOPICS))
    return (f'<form class="card form rv" id="contactForm" method="post" data-endpoint="{e(FORM_ENDPOINT if FORM_ACCESS_KEY else "")}" data-sending="{e(F["sending"])}" data-ok="{e(F["ok"])}" data-fail="{e(F["fail"])}" data-off="{e(F["off"])}">'
            f'<input type="hidden" name="access_key" value="{e(FORM_ACCESS_KEY)}"><input type="hidden" name="subject">'
            f'<fieldset class="picks"><legend>{e(F["q"])}</legend>{chips}</fieldset>'
            '<div class="row">' + field('name', 'text', F['name'], ' required maxlength="100" autocomplete="name"') + field('email', 'email', F['email'], ' required maxlength="150" autocomplete="email" dir="ltr"') + '</div>'
            + groups +
            f'<label class="field"><span class="lbl">{e(F["message"])}</span><textarea name="message" rows="5" required maxlength="3000"></textarea></label>'
            '<input class="trap" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">'
            f'<div class="send"><button type="submit" class="btn-ghost go" disabled>{e(F["send"])}</button><span class="lbl">{e(F["note"])}</span></div>'
            '<p class="status" role="status"></p></form>')

SECTION_IDS = ['about', 'experience', 'skills', 'awards', 'insights', 'workshops', 'speaking', 'projects', 'achievements', 'contact']

MILESTONES = [
 ('2009', ('Joins the National Library and Archives', 'ينضم إلى الأرشيف والمكتبة الوطنية'), ('Network management, information security and technical support.', 'إدارة الشبكات وأمن المعلومات والدعم الفني.')),
 ('2014', ('Graduates in digital forensics', 'يتخرّج في الأدلة الجنائية الرقمية'), ('BSc, The American University in the Emirates.', 'بكالوريوس، الجامعة الأمريكية في الإمارات.')),
 ('2020', ('Leads IT & digital solutions', 'يقود تقنية المعلومات والحلول الرقمية'), ('Digital repositories, the newspaper archive, media management and ISO/IEC 27001.', 'المستودعات الرقمية وأرشيف الصحف وإدارة الوسائط وشهادة ISO/IEC 27001.')),
 ('2020', ('Master of IT management & governance', 'ماجستير إدارة وحوكمة تقنية المعلومات'), ('Canadian University Dubai.', 'الجامعة الكندية في دبي.')),
 ('2025', ('World CIO 200 “Leader” and GITEX', 'لقب «قائد» في جوائز World CIO 200 ومعرض جيتكس'), ('Recognised in the UAE edition; launches the Al Isdarat AI publications app.', 'تكريم في نسخة الإمارات، وإطلاق تطبيق «الإصدارات» المدعوم بالذكاء الاصطناعي.')),
 ('2026', ('Fourteen AI agents and ELIA committee chair', 'أربعة عشر وكيلًا ذكيًا ورئاسة لجنة في جمعية المكتبات'), ('Launches the agents in June, trains 170 professionals, presents in Rabat.', 'إطلاق الوكلاء في يونيو، وتدريب 170 مختصًا، وتقديم ورقة بحثية في الرباط.')),
]
GALLERY = [
 ('nla-itexpo-2026-12', 'On stage, NLA IT Expo 2026', 'على المنصة، معرض NLA IT Expo 2026'),
 ('afli-37th-morocco-2026-01', 'Honoured at the 37th AFLI conference, Rabat, 2026', 'تكريمه في المؤتمر السابع والثلاثين للاتحاد العربي للمكتبات والمعلومات، الرباط، 2026'),
 ('cio200-uae-2025-trophy', 'World CIO 200 trophy, UAE 2025', 'كأس جوائز World CIO 200، الإمارات 2025'),
 ('aud-dubai-2026-10-01', 'Workshop, American University in Dubai, 2026', 'ورشة عمل، الجامعة الأمريكية في دبي، 2026'),
 ('nla-itexpo-2026-04', 'NLA IT Expo 2026', 'معرض NLA IT Expo 2026'),
 ('nabd-al-falah-2026-08-01', 'Workshop, Nabd Al Falah Centre, 2026', 'ورشة عمل، مركز نبض الفلاح، 2026'),
 ('aud-dubai-2026-10-02', 'Workshop, American University in Dubai, 2026', 'ورشة عمل، الجامعة الأمريكية في دبي، 2026'),
 ('adibf-2025-book-fair-01', 'Abu Dhabi International Book Fair 2025', 'معرض أبوظبي الدولي للكتاب 2025'),
 ('albania-delegation-visit-2025-01', 'Albanian delegation visit, 2025', 'زيارة وفد ألباني، 2025'),
]
BLOG = [
 (('Why we built our own GPT: lessons from nlaGPT', 'On-premise AI for a national archive: privacy, cost and adoption.'), ('لماذا بنينا نموذجنا الخاص: دروس من nlaGPT', 'ذكاء اصطناعي داخلي لأرشيف وطني: الخصوصية والتكلفة والتبنّي.')),
 (('Cloud or local? A practical guide for librarians', 'From the Day 2 workshop: AnythingLLM, Ollama or LM Studio, and guardrails.'), ('سحابي أم محلي؟ دليل عملي لأمناء المكتبات', 'من ورشة اليوم الثاني: AnythingLLM أو Ollama أو LM Studio، مع الضوابط اللازمة.')),
 (('Six AI systems, one archive', 'How face and image similarity, OCR, transcription, RAG and RPA work together.'), ('ستة أنظمة ذكاء اصطناعي، أرشيف واحد', 'كيف تعمل معًا مطابقة الوجوه والصور، والتعرّف الضوئي على النصوص، والتفريغ النصي، والاسترجاع المعزّز، وأتمتة العمليات.')),
 (('The end of search as we know it', 'A blog-length version of his 2025 article.'), ('نهاية البحث كما نعرفه', 'نسخة مختصرة من مقاله المنشور عام 2025.')),
 (('Leading people through AI anxiety', 'What to say when staff worry AI will take their jobs.'), ('قيادة الفرق وسط القلق من الذكاء الاصطناعي', 'ماذا نقول حين يخشى الموظفون أن يأخذ الذكاء الاصطناعي وظائفهم.')),
 (('From 1968 to agentic AI', "The National Library and Archives' digital journey, as a timeline."), ('من 1968 إلى الذكاء الاصطناعي الوكيل', 'الرحلة الرقمية للأرشيف والمكتبة الوطنية في خط زمني.')),
]
AR_MONTHS = dict(Jan='يناير', Feb='فبراير', Mar='مارس', Apr='أبريل', May='مايو', Jun='يونيو', Jul='يوليو', Aug='أغسطس', Sep='سبتمبر', Oct='أكتوبر', Nov='نوفمبر', Dec='ديسمبر')
def ar_date(s): return re.sub(r'\b(' + '|'.join(AR_MONTHS) + r')\b', lambda m: AR_MONTHS[m.group(1)], s)

SHIELD = '<svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 1.5l5 2v4c0 3.2-2.2 5.6-5 6.9C5.2 13.1 3 10.7 3 7.5v-4l5-2z"/><path d="M5.8 8l1.6 1.6L10.4 6.5"/></svg>'
CHEV = '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 5l4 4 4-4"/></svg>'
SEARCH = '<svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="7" cy="7" r="4.6"/><path d="M10.5 10.5L14 14"/></svg>'
THEME_ICONS = '<svg class="moon" width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13.5 9.6A5.8 5.8 0 0 1 6.4 2.5 5.8 5.8 0 1 0 13.5 9.6z"/></svg><svg class="sun" width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="3.2"/><path d="M8 1v1.6M8 13.4V15M1 8h1.6M13.4 8H15M3 3l1.1 1.1M11.9 11.9L13 13M3 13l1.1-1.1M11.9 4.1L13 3"/></svg>'
MENU = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M2.5 4.5h11M2.5 8h11M2.5 11.5h11"/></svg>'


def build(L):
    T = UI_TEXT[L]; ar = L == 'ar'; t = lambda d: d[L]
    out = []; P = out.append

    def head(num, key, sid, **fmt):
        title, sub = T[key]
        return (f'<div class="head" id="{sid}">'
                f'<div class="kick rv"><span>{e(sub.format(**fmt))}</span><span class="rule" aria-hidden="true"></span></div>'
                f'<h2 class="rv">{e(title)}</h2></div>')

    def tile(image, kick, title, text, alt='', link=None, link_text=''):
        pic = f'<img src="{image}" alt="{e(alt)}" loading="lazy">' if image else '<span class="bar" aria-hidden="true"></span>'
        body = f'<span class="d">{e(text)}</span>' if text else ''
        more = f'<a class="more" href="{e(link)}" target="_blank" rel="noopener">{e(link_text)}</a>' if link else ''
        return f'<article class="card tile rv">{pic}<div class="tx"><span class="k">{e(kick)}</span><h3 class="t" style="margin:0">{e(title)}</h3>{body}{more}</div></article>'

    # header
    nav = ''.join(f'<a href="#{i}">{e(lbl)}</a>' for i, lbl in zip(SECTION_IDS, T['nav']))
    P(f'<a class="skip" href="#main">{e(T["skip"])}</a>'
      f'<header class="top"><div class="wrap"><a class="brand" href="#top"><i aria-hidden="true"></i>{e(profile["name"][L])}</a>'
      f'<nav class="nav" id="nav" aria-label="{e(T["menu"])}">{nav}</nav>'
      f'<div class="tools"><button class="btn-ghost" type="button" id="palBtn" aria-haspopup="dialog">{SEARCH}<span class="label-k">{e(T["search"])}</span> <kbd class="label-k">Ctrl K</kbd></button>'
      f'<button class="btn-ghost theme-btn" type="button" id="themeBtn" aria-pressed="false" aria-label="{e(T["night"])}" title="{e(T["night"])}">{THEME_ICONS}</button>'
      f'<a class="btn-ghost" href="{T["other_href"]}" hreflang="{T["other_lang"]}" lang="{T["other_lang"]}">{e(T["other"])}</a>'
      f'<button class="btn-ghost menu-btn" type="button" id="menuBtn" aria-expanded="false" aria-controls="nav">{MENU}<span class="label-m">{e(T["menu"])}</span></button></div></div>'
      '<div class="prog" aria-hidden="true"></div></header>')
    P('<main id="main">')

    # 01 hero
    other_name = profile['name']['en' if ar else 'ar']
    P(f'<section class="hero" id="top"><div class="wrap"><div>'
      f'<h1><span class="ln"><span>{e(T["h1"][0])}</span></span><span class="ln"><span>{e(T["h1"][1])}</span></span></h1>'
      f'<p class="alt" lang="{"en" if ar else "ar"}" dir="{"ltr" if ar else "rtl"}" style="text-align:{"right" if ar else "left"}">{e(other_name)}</p>'
      f'<p class="role">{e(profile["title"][L])}<br><span>{e(profile["organization"][L])}</span></p></div>'
      f'<div class="portrait"><span class="orb a" aria-hidden="true"></span><span class="orb b" aria-hidden="true"></span><span class="frame" aria-hidden="true"></span>'
      f'<div class="photo"><img src="assets/img/portrait.jpg" alt="{e(profile["name"][L])}" width="420" height="500"></div>'
      '</div></div></section>')

    # 02 about
    facts = [T['role_short'], profile['organization'][L], T['also'], profile['location'][L], '، '.join(profile['languages'][L]) if ar else ', '.join(profile['languages'][L])]
    P(f'<section class="sec"><div class="wrap">{head(2, "s_about", "about")}<div class="about">'
      '<div class="bio rv">' + ''.join(f'<p>{e(p)}</p>' for p in about['long'][L]) + '</div><aside>'
      f'<figure class="card rv"><img src="{img("nla-itexpo-2026-12")}" alt="{e(T["caption"])}" loading="lazy"><figcaption>{e(T["caption"])}</figcaption></figure>'
      '<dl class="card facts rv">' + ''.join(f'<dt>{e(k)}</dt><dd>{e(v)}</dd>' for k, v in zip(T['facts'], facts)) + '</dl></aside></div></div></section>')

    # 03 experience
    P(f'<section class="sec"><div class="wrap">{head(3, "s_exp", "experience")}<div class="exp">'
      '<div class="tl"><span class="track" aria-hidden="true"></span><span class="fill" aria-hidden="true"></span><ol>')
    for y, h, d in MILESTONES:
        i = 1 if ar else 0
        P(f'<li class="rv"><span class="dot" aria-hidden="true"></span><span class="y">{y}</span><span class="h">{e(h[i])}</span><span class="p">{e(d[i])}</span></li>')
    P(f'</ol></div><div class="roles"><span class="lbl rv">{e(T["roles_hint"])}</span>')
    for k, r in enumerate(timeline):
        pts = ''.join(f'<li>{e(p)}</li>' for p in r['points'][L])
        per = r['period_ar'] if ar else r['period']
        P(f'<details class="card role rv"{" open" if k == 0 else ""}><summary><span><span class="per">{e(per)}</span><span class="rt">{e(r["role"][L])}</span><span class="org">{e(r["org"][L])}</span></span><span class="chev">{CHEV}</span></summary><ul>{pts}</ul></details>')
    P('</div></div></div></section>')

    # 04 skills & education
    P(f'<section class="sec"><div class="wrap">{head(4, "s_skills", "skills")}<div class="skills">'
      f'<div class="stack rv"><span class="lbl">{e(T["lead"])}</span><div class="chips">' + ''.join(f'<span class="chip g">{e(s)}</span>' for s in skills['core'][L]) +
      f'</div><span class="lbl" style="margin-top:10px">{e(T["tech"])}</span><div class="chips">' + ''.join(f'<span class="chip">{e(s)}</span>' for s in skills['tech'][L]) + '</div></div>'
      '<div class="stack">' + ''.join(tile(None, d['years_ar'] if ar else d['years'], d['degree'][L], d['school'][L]) for d in edu) + '</div></div></div></section>')

    # 05 awards
    pers = [a for a in awards if a['personal'] and not a.get('nomination')]; noms = [a for a in awards if a.get('nomination')]; inst = [a for a in awards if not a['personal']]
    pc = len(pers) if not ar else {1: 'جائزة شخصية', 2: 'جائزتان شخصيتان'}.get(len(pers), f'{len(pers)} جوائز شخصية')
    P(f'<section class="sec"><div class="wrap">{head(5, "s_awards", "awards", p=pc, i=len(inst))}'
      '<div class="grid2">' + ''.join(tile(img(a.get('image')), f'{a["year"]} · {T["personal"]}', a['name'][L], a['text'][L], a['name'][L]) for a in pers) + '</div>'
      f'<p class="lbl rv" style="margin:0">{e(T["inst_head"])}</p>'
      '<div class="grid2">' + ''.join(tile(img(a.get('image')) if a.get('image') and 'logo' not in a['image'] else None, f'{a["year"]} · {T["inst"]}', a['name'][L], a['text'][L], a['name'][L]) for a in inst) + '</div>'
      + (f'<p class="lbl rv" style="margin:0">{e(T["noms"])}</p><div class="grid2">' + ''.join(tile(None, f'{a["year"]} · {T["nom"]}', a['name'][L], a['text'][L]) for a in noms) + '</div>' if noms else '')
      + '</div></section>')

    # 10 insights
    P(f'<section class="sec"><div class="wrap">{head(10, "s_ins", "insights", n=len(pubs))}<div class="grid2">')
    for p in pubs:
        lang = T['lang_ar'] if p['lang'] == 'AR' else T['lang_en']
        link = p.get('pdf') or p.get('link')
        a = f'<a href="{e(link)}" target="_blank" rel="noopener">{e(T["book" if p.get("kind") == "book" else "read"])}</a>' if link else ''
        body = f'<span class="k">{p["year"]} · {e(p["where"])} · {e(lang)}</span><h3 class="t" style="margin:0">{e(p["title"][L])}</h3><span class="d">{e(p["text"][L])}</span>{a}'
        if p.get('image'):
            P(f'<article class="card pub book rv"><a class="cover" href="{e(link)}" target="_blank" rel="noopener"><img src="{e(p["image"])}" alt="{e(T["cover"])}" width="560" height="792" loading="lazy"></a><div class="pb">{body}</div></article>')
        else:
            P(f'<article class="card pub rv">{body}</article>')
    P('</div></div></section>')

    # 06 workshops
    tot = sum(w['participants'] for w in work['items'])
    wimg = {'Nabd Al Falah': 'nabd-al-falah-2026-08-01', 'American University': 'aud-dubai-2026-10-01'}
    P(f'<section class="sec"><div class="wrap">{head(6, "s_work", "workshops", n=len(work["items"]), t=tot)}<p class="lede rv">{e(work["intro"][L])}</p><div class="grid2">')
    for w in work['items']:
        im = next((img(v) for k, v in wimg.items() if k in w['venue']['en']), None)
        P(tile(im, f'{w["date_ar"] if ar else w["date"]} · {w["participants"]} {T["participants"]}', w['title'][L], w['venue'][L], w['venue'][L]))
    P(tile(None, T['practised'], T['handson'], ' '.join(work['tools'][L])) + '</div>'
      f'<div class="rv"><a class="btn-ghost" href="#contact" style="padding:12px 20px;border-radius:999px">{e(T["invite"])}</a></div></div></section>')

    # 07 speaking & media
    mcount = len(media) if not ar else (f'{len(media)} ظهورات إعلامية' if 3 <= len(media) <= 10 else f'{len(media)} ظهورًا إعلاميًا')
    P(f'<section class="sec"><div class="wrap">{head(7, "s_speak", "speaking", n=len(speaking), m=mcount)}<div class="grid2">' +
      ''.join(tile(img(s.get('image')), s['date_ar'] if ar else s['date'], s['event'][L], s['text'][L], s['event'][L]) for s in speaking) + '</div>'
      f'<p class="lbl rv" id="media" style="margin:0">{e(T["in_media"])}</p><div class="grid2">' +
      ''.join(tile(None, ar_date(m['date']) if ar else m['date'], m['outlet'][L], m['text'][L], link=m.get('link'), link_text=T['watch']) for m in media) + '</div></div></section>')

    # 08 projects (no photos — drawers)
    P(f'<section class="sec"><div class="wrap">{head(8, "s_proj", "projects", n=len(projects["items"]), g=len(projects["groups"]))}')
    for gk, g in projects['groups'].items():
        items = [p for p in projects['items'] if p['group'] == gk]
        P(f'<div class="drawer"><h3 class="front rv">{e(g[L])}</h3><div class="body">' + ''.join(f'<div class="file"{" data-nosearch" if p.get("search") is False else ""}><b>{e(p["name"][L])}</b><span>{e(p["text"][L])}</span></div>' for p in items) + '</div></div>')
    P('</div></section>')

    # 09 achievements
    P(f'<section class="sec"><div class="wrap">{head(9, "s_ach", "achievements")}<div class="grid3">' +
      ''.join(f'<article class="card ach rv"><span class="k">{i+1:02d}</span><h3 class="t" style="margin:0">{e(a["title"][L])}</h3><span class="d">{e(a["text"][L])}</span></article>' for i, a in enumerate(ach)) + '</div></div></section>')

    # 11 gallery
    P(f'<section class="sec"><div class="wrap">{head(11, "s_gal", "gallery", n=len(GALLERY))}<div class="gal">' +
      ''.join(f'<figure class="card rv{" wide" if i in (0, 5, 7) else ""}"><img src="{img(k)}" alt="{e(ca if ar else ce)}" loading="lazy"><figcaption>{e(ca if ar else ce)}</figcaption></figure>' for i, (k, ce, ca) in enumerate(GALLERY)) + '</div></div></section>')

    # 12 blog
    P(f'<section class="sec"><div class="wrap">{head(12, "s_blog", "blog")}<div class="grid3">' +
      ''.join(f'<article class="card ach rv"><span class="k" style="color:var(--dim)">{e(T["soon"])}</span><h3 class="t" style="margin:0">{e(b[1 if ar else 0][0])}</h3><span class="d">{e(b[1 if ar else 0][1])}</span></article>' for b in BLOG) + '</div></div></section>')

    # 13 contact (no email, no phone, no CV — by request)
    c = profile['contact']
    links = [('LinkedIn', 'abdulazez-alamim', c['linkedin']), ('ResearchGate', 'Abdulazez Alamim', c['researchgate']), (T['website'], 'asa1918.ae', c['website'])]
    P(f'<section class="sec"><div class="wrap">{head(13, "s_contact", "contact")}<div class="contact">'
      f'<div class="card intro rv"><h3>{e(T["contact_h"])}</h3><p>{e(profile["tagline"][L])}</p></div>'
      '<div class="card links rv">' + ''.join(f'<a href="{e(u)}" target="_blank" rel="noopener"><span>{e(k)}</span><span dir="ltr" style="text-align:{"right" if ar else "left"}">{e(v)}</span></a>' for k, v, u in links) + '</div>'
      '</div>' + contact_form(L) + '</div></section></main>')
    P(f'<footer>{e(T["footer"])}</footer>')
    P(f'<dialog class="pal" id="pal" aria-label="{e(T["search"])}"><input type="search" id="palInput" placeholder="{e(T["pal_ph"])}" aria-label="{e(T["search"])}" autocomplete="off"><ul id="palList" role="listbox"></ul></dialog>')

    page = f'''<!doctype html>
<html lang="{L}" dir="{"rtl" if ar else "ltr"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(T["title"])}</title>
<meta name="description" content="{e(T["desc"])}">
<link rel="alternate" hreflang="en" href="index.html"><link rel="alternate" hreflang="ar" href="ar.html">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="profile"><meta property="og:title" content="{e(profile["name"][L])}"><meta property="og:description" content="{e(T["desc"])}"><meta property="og:image" content="assets/img/portrait.jpg"><meta property="og:locale" content="{"ar_AE" if ar else "en_GB"}">
<meta name="theme-color" content="#F6F8FB">
<link rel="stylesheet" href="css/site.css">
<script>try{{if(localStorage.getItem("theme")==="dark")document.documentElement.dataset.theme="dark"}}catch(e){{}}</script>
</head>
<body>
<div class="page">
{chr(10).join(out)}
</div>
<script>window.PAL = {json.dumps({"sec": T["pal_sec"], "proj": T["pal_proj"]}, ensure_ascii=False)};</script>
<script src="js/site.js" defer></script>
</body>
</html>
'''
    with open(os.path.join(HERE, 'index.html' if L == 'en' else 'ar.html'), 'w', encoding='utf-8') as f:
        f.write(page)
    return len(page)

if __name__ == '__main__':
    for L in ('en', 'ar'):
        print(L, build(L), 'bytes')
