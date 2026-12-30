from pathlib import Path
import json,html,re
from urllib.parse import quote
ROOT=Path(__file__).parent
D=ROOT/'docs'
cfg=json.loads((ROOT/'site-config.json').read_text())
image_manifest=json.loads((ROOT/'image-manifest.json').read_text())
firm=cfg['brand']; initials='A·V'; services=cfg['services']; projects=cfg['projects']; origin=cfg.get('siteOrigin','').rstrip('/')
featured=[next(p for p in services if p['slug']==slug) for slug in cfg['featuredServiceSlugs']]
FAQ=[tuple(x) for x in cfg['faq']]
pages=[]
testimonial_intro="Customer care principles for this demonstration. No verified reviews were supplied."
testimonial_attribution="Our approach"
testimonial_disclaimer="Service philosophy · Not a review"

def e(s): return html.escape(str(s),quote=True)

def reference_value(key):
 return cfg.get('templateStudio',{}).get(key,'')

def phone_display():
 value=(cfg.get('phone') or reference_value('phone')).strip()
 return f'<a href="tel:{e("".join(c for c in value if c.isdigit() or c=="+"))}" aria-label="{e(value if cfg.get("phone") else "Sample phone "+value)}">{e(value)}</a>' if value else '[Verified telephone number]'

def email_display():
 value=(cfg.get('email') or reference_value('email')).strip()
 return f'<a href="mailto:{e(value)}" aria-label="{e(value if cfg.get("email") else "Sample email "+value)}">{e(value)}</a>' if value else '[Verified email address]'

def address_display():
 return e(cfg.get('officeAddress') or reference_value('address') or '[Verified office address]')

def hours_display():
 return e(cfg.get('officeHours') or reference_value('officeHours') or '[Approved office hours]')

def directions_link():
 address=cfg.get('officeAddress') or reference_value('address')
 label='Get directions' if cfg.get('officeAddress') else 'Get directions (sample location)'
 return f'<a class="footer-directions" href="https://www.google.com/maps/search/?api=1&amp;query={quote(address)}" target="_blank" rel="noopener noreferrer">{label}</a>' if address else ''

def im(name,alt='',cls='',loading='lazy'):
  asset=image_manifest.get(name,{})
  srcset=', '.join(f'{v["file"]} {v["width"]}w' for v in asset.get('variants',[]))
  dim=f' width="{asset["width"]}" height="{asset["height"]}"' if asset else ''
  sizes='100vw' if cls=='hero-media' else ('100vw' if loading=='eager' else '(max-width: 768px) 100vw, (max-width: 1024px) 50vw, 45vw')
  responsive=f' srcset="{e(srcset)}" sizes="{sizes}"' if srcset else ''
  return f'<img src="{e(name)}" alt="{e(alt)}" class="{e(cls)}" loading="{loading}" decoding="async"{dim}{responsive}'+(' fetchpriority="high"' if cls=='hero-media' else '')+'>'

def brand():return f'<a class="brand" href="index.html" aria-label="{e(firm)} home"><span class="brandmark" aria-hidden="true">{e(initials)}</span><span class="wordmark">{e(firm.upper())}<small>{e(cfg["tagline"])}</small></span></a>'

def link(f,label,current,extra=''):
 return f'<a href="{f}" {extra}'+(' aria-current="page"' if f==current else '')+f'>{e(label)}</a>'

def social_icons():
 # Use the reference's supplied studio profiles without presenting them as HVAC company profiles.
 profiles=cfg.get('firmSocials') or cfg.get('templateStudio',{}).get('socials',{})
 label='Company social profiles' if cfg.get('firmSocials') else cfg.get('socialLabel','Template studio social links')
 glyphs={
 'Facebook':'<path fill="currentColor" d="M14 8h3V4h-3c-3.4 0-5 2-5 5v2H6v4h3v7h4v-7h3l1-4h-4V9c0-.7.3-1 1-1Z"/>',
 'Instagram':'<rect x="3" y="3" width="18" height="18" rx="5" stroke="currentColor" stroke-width="1.8" fill="none"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.5" cy="6.6" r="1.2" fill="currentColor"/>',
 'X':'<path fill="currentColor" d="M4 3h5l4.2 6 5.2-6H21l-6.6 7.9L21 21h-5l-4.6-6.6L5.8 21H3l7-8.5L4 3Zm3 2 10.1 14h1.4L8.4 5H7Z"/>',
 'LinkedIn':'<path fill="currentColor" d="M3 8h4v13H3V8Zm2-5a2 2 0 1 1 0 4 2 2 0 0 1 0-4Zm4 5h4v2c.8-1.5 2-2.3 4-2.3 3.2 0 4 2 4 5V21h-4v-7.3c0-1.5-.6-2.2-1.7-2.2-1.5 0-2.3 1-2.3 2.5v7H9V8Z"/>'}
 return f'<div class="social-links" aria-label="{e(label)}">'+''.join(f'<a class="social-icon" href="{e(url)}" target="_blank" rel="noopener noreferrer" aria-label="{e(name)} ({e(label)})" title="{e(name)}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">{glyphs.get(name,"")}</svg></a>' for name,url in profiles.items() if name in glyphs and url)+'</div>'

def topbar():
 icons={
  "phone":'<path d="M5 3h4l2 5-3 2a13 13 0 0 0 6 6l2-3 5 2v4c0 1-1 2-2 2A18 18 0 0 1 3 5c0-1 1-2 2-2Z"/>',
  "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  "pin":'<path d="M12 21s7-6 7-13a7 7 0 1 0-14 0c0 7 7 13 7 13Z"/><circle cx="12" cy="8" r="2.4"/>'}
 def icon(name):return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</svg>'
 return f'<div class="top-info"><div class="container top-info-inner"><div class="top-contact-cluster"><span class="info-detail">{icon("phone")}{phone_display()}</span><span class="info-detail">{icon("clock")}<span>{hours_display()}</span></span><span class="info-detail top-location">{icon("pin")}<span>{address_display()}</span></span></div><div class="top-brand-cluster"><span class="top-demo">HVAC template · Sample details</span><span class="top-social">{social_icons()}</span></div></div></div>'

def theme_css():
 return f"""/* Generated from site-config.json. Change brand and font here via configuration. */
:root {{
  --primary-color: {cfg['primaryColor']};
  --heading-font: '{cfg['headingFont']}', Arial, sans-serif;
  --body-font: '{cfg['font']}', Arial, sans-serif;
  --website-font: var(--body-font);
  --accent-color: {cfg["accentColor"]};
  --background-color: {cfg["backgroundColor"]};
  --brand: var(--accent-color);
  --font: var(--body-font);
  --brand-dark: {cfg["themeColors"]["accentText"]};
  --brand-light: {cfg["themeColors"]["accentLight"]};
  --dark: var(--primary-color);
  --ink: {cfg["themeColors"]["ink"]};
  --paper: var(--background-color);
  --white: {cfg["themeColors"]["surface"]};
  --muted: {cfg["themeColors"]["muted"]};
  --line: {cfg["themeColors"]["border"]}80;
  {" ".join(f"{k}: {v};" for k,v in cfg.get("paletteTones",{}).items())}
}}
"""

def footer():
 links=[('index.html','Home'),('about.html','About'),('services.html','HVAC services'),('maintenance-plans.html','Maintenance plans'),('projects.html','Projects'),('team.html','Team'),('blog.html','Blog'),('faqs.html','FAQs'),('service-areas.html','Service Areas'),('contact.html','Contact')]
 pin='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-6.2 7-13a7 7 0 1 0-14 0c0 6.8 7 13 7 13Z"/><circle cx="12" cy="9" r="2.6"/></svg>'
 phone='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-3 2a13 13 0 0 0 6 6l2-3 5 2v4c0 1-1 2-2 2A18 18 0 0 1 3 5c0-1 1-2 2-2Z"/></svg>'
 return f'<footer class="footer hvac-footer"><div class="container"><nav class="hvac-footer-nav" aria-label="Footer navigation">{"".join(link(f,n,"") for f,n in links)}</nav><div class="footer-service-links" aria-label="HVAC service categories"><a href="services.html?category=Residential#service-catalogue">Residential HVAC</a><a href="services.html?category=Commercial#service-catalogue">Commercial HVAC</a><a href="services.html?category=Indoor%20Air%20Quality#service-catalogue">Indoor Air Quality</a><a href="services.html?category=Additional%20Services#service-catalogue">Additional Services</a></div><div class="hvac-footer-grid"><div class="hvac-footer-location"><div class="hvac-footer-icon">{pin}</div><h3>Location</h3><p class="hvac-footer-detail">{address_display()}</p><p>{email_display()}</p>{directions_link()}<p class="hvac-sample-note">Sample studio address, not an HVAC service location.</p></div><div class="hvac-footer-brand">{brand()}<p class="hvac-footer-tagline">Comfort, carefully considered.</p>{social_icons()}<span class="hvac-sample-note">Template studio · Nice Digitals</span></div><div class="hvac-footer-contact"><div class="hvac-footer-icon">{phone}</div><h3>Let’s talk</h3><p>Discuss your heating, cooling and comfort needs.</p><div class="hvac-footer-phone">{phone_display()}</div><p class="hvac-footer-detail">{hours_display()}<br>Emergency: {e(cfg.get("emergencyPhone") or reference_value("emergencyPhone"))}</p><a class="btn dark" href="contact.html">Request HVAC Service</a><p class="hvac-sample-note">Sample contact details from the brief.</p></div></div><div class="hvac-footer-bottom"><p>© 2026 {e(firm)} · HVAC website demonstration. Not an operating HVAC business.</p><div><a href="terms.html">Disclaimer</a> <span>|</span> <a href="privacy.html">Privacy</a> <span>|</span> <a href="sitemap.xml">Site map</a> <span>|</span> <a href="image-credits.html">Image credits</a></div><p>Illustrative content. No completed projects or guarantees are represented.</p></div></div></footer><button class="backtop" type="button" aria-label="Back to top">Back to top</button>'

def sidebar_testimonials():
 items=cfg['principles']
 slides=''.join(f'<div class="sidebar-testimonial-slide" data-sidebar-slide="{i}"'+(' hidden' if i else '')+f'><span class="sidebar-quote-mark" aria-hidden="true">“</span><h4>{e(x["title"])}</h4><p>{e(x["text"])}</p><small>{e(testimonial_attribution)}<br>{e(testimonial_disclaimer)}</small></div>' for i,x in enumerate(items))
 return f'<section class="sidebar-panel sidebar-testimonials" data-sidebar-testimonials><h3>Testimonials</h3><p class="sidebar-review-disclaimer">{e(testimonial_intro)}</p><div class="sidebar-testimonial-stage" aria-live="polite">{slides}</div><div class="sidebar-testimonial-controls"><button type="button" data-sidebar-prev aria-label="Previous testimonial example">‹</button><span data-sidebar-status>01 / {len(items):02}</span><button type="button" data-sidebar-next aria-label="Next testimonial example">›</button></div></section>'

def with_detail_sidebars(body):
 # Wrap each template's existing detail aside once, then append the reusable carousel.
 return re.sub(r'<aside class="(?:aside(?: reveal)?|sidebar reveal)">([\s\S]*?)</aside>',lambda m:f'<aside class="detail-sidebar reveal"><section class="sidebar-panel">{m.group(1)}</section>{sidebar_testimonials()}</aside>',body)

def page(file,title,desc,body):
 pages.append(file)
 body=with_detail_sidebars(body)
 og=origin+'/'+file if origin else ''
 hero_image=re.search(r'<(?:section|div)[^>]*class="(?:innerhero|hero classic-hero)"[^>]*>.*?<img src="([^"]+)"',body,re.S)
 social_photo=hero_image.group(1) if hero_image else 'images/hero-hvac.webp'
 canonical=f'<link rel="canonical" href="{e(og)}">' if og else ''
 (D/file).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex,nofollow"><meta property="og:title" content="{e(title+' | '+firm)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{e(og)}"><meta property="og:image" content="{e(origin+'/'+social_photo)}">{canonical}<title>{e(title)} | {e(firm)}</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="css/style.css"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400..700&amp;family=Khand:wght@400;500;600;700&amp;display=swap"><script src="js/main.js" defer></script></head><body class="hvac-edition"><a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"><span></span></div>{header(file)}<main id="main" class="{'homepage-flow' if file=='index.html' else 'innerpage-flow'}">{body}</main>{footer()}</body></html>''')

def inner(title,desc,image,crumb=None):
 path=f'<a href="index.html">Home</a><span>/</span>'+((f'<a href="services.html">HVAC services</a><span>/</span>') if crumb else '')+f'<span aria-current="page">{e(title)}</span>'
 return f'<section class="innerhero">{im("images/"+image,"Illustrative HVAC equipment and service photography",loading="eager")}<div class="container"><div class="breadcrumbs" aria-label="Breadcrumb">{path}</div><div class="eyebrow">{e(firm)} • HVAC services</div><h1>{e(title)}</h1><p>{e(desc)}</p></div></section>'

def heading(over,title,description=''):return f'<div class="section-head"><div><div class="eyebrow reveal">{e(over)}</div><h2 class="reveal">{title}</h2></div>'+ (f'<p class="reveal">{e(description)}</p>' if description else '')+'</div>'

def cta(title='Comfort starts here.'):
 return f'<section class="cta"><div class="container"><div class="reveal"><div class="eyebrow accent">Your next step</div><h2>{e(title)}</h2><p>Tell us about your heating or cooling needs. This is a sample service request experience, not a confirmed booking.</p></div><a href="contact.html" class="btn reveal">Request HVAC Service</a></div></section>'

def faq(items=FAQ,prefix='faq'):
 return '<div class="faq-list">'+''.join(f'<div class="faq-item reveal"><button type="button" aria-expanded="false" aria-controls="{prefix}-{i}">{e(q)}<span class="plus" aria-hidden="true"></span></button><div class="faq-answer" id="{prefix}-{i}" inert><div><p>{e(a)}</p></div></div></div>' for i,(q,a) in enumerate(items))+'</div>'

def mapsection():
 addr=cfg.get('officeAddress','')
 if addr and cfg.get('mapEmbedUrl',''):
  m=f'<iframe class="map-frame" loading="lazy" title="Office map" src="{e(cfg["mapEmbedUrl"])}"></iframe>'
  ad=f'<p>{e(addr)}</p><a class="link-underline" href="https://www.google.com/maps/search/?api=1&amp;query={quote(addr)}" target="_blank" rel="noopener">Get directions</a>'
 else:
  sample=cfg.get('templateStudio',{}).get('address','')
  if sample:
   q=quote(sample)
   m=f'<iframe class="map-frame" loading="lazy" title="Illustrative Google map of template reference location" src="https://maps.google.com/maps?q={q}&amp;output=embed"></iframe>'
   ad=f'<p class="map-note">Example map using the studio reference address. This is not a verified HVAC service location.</p><p>{e(sample)}</p><a class="link-underline" href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener noreferrer">Get directions to example location</a>'
  else:
   m='<div class="map-demo" role="img" aria-label="Illustrative map placeholder, no office location set"><div class="map-label"><strong>Office map</strong><br>Verified location required</div></div>'
   ad='<p>Replace this map with the actual office address and approved map embed when adapting the template for a client.</p><a class="link-underline" href="service-areas.html">Explore location layout</a>'

 return f'<section class="section small stone" id="office"><div class="container map-wrap"><div class="reveal"><div class="eyebrow">Find our office</div><h2>Visit us.</h2>{ad}</div><div class="reveal">{m}</div></div></section>'

def advisory_cards(href="contact.html#contactForm"):
 return '<div class="advisory-grid">'+''.join(f'<article class="advisory-option reveal"><h3>{e(a["title"])}</h3><p>{e(a["description"])}</p><ul>'+''.join(f'<li>{e(x)}</li>' for x in a['features'])+f'</ul><a class="btn secondary" href="{e(href)}">Schedule maintenance</a></article>' for a in cfg['plans'])+'</div>'

def hvac_section_title(over,title,desc="",cta_href="",cta_text=""):
 return f'<div class="hvac-section-title reveal"><div><span class="hvac-kicker">{e(over)}</span><h2>{e(title)}</h2>'+ (f'<p>{e(desc)}</p>' if desc else '')+f'</div>'+ (f'<a class="btn secondary" href="{e(cta_href)}">{e(cta_text)}</a>' if cta_href else '')+'</div>'

def hvac_about():
 return f'<section class="hvac-section hvac-white about-editorial" id="welcome"><div class="container about-editorial-grid"><div class="about-editorial-copy reveal"><span class="hvac-kicker">About our company</span><h2>Reliable service.<br>Year-round comfort.</h2><p class="hvac-intro">Heating and cooling should feel straightforward.</p><p>At {e(firm)}, comfort begins with understanding the system and the space. This demo presents a configurable HVAC service company, with transparent options and a practical service approach.</p><ul class="about-editorial-points"><li><span aria-hidden="true">✓</span> Thoughtful service</li><li><span aria-hidden="true">✓</span> Clear communication</li></ul><a class="btn dark" href="about.html">Explore our company</a></div><div class="about-editorial-visual reveal"><div class="about-editorial-image">{im("images/service-hvac-system-design-and-planning.webp","Illustrative HVAC professionals reviewing mechanical plans")}</div><div class="about-editorial-inset">{im("images/exterior-condenser.webp","Outdoor residential air conditioning equipment")}</div><div class="about-editorial-note"><span class="hvac-kicker">Our approach</span><h3>Comfort first.</h3><p>Clear communication, thoughtful service.</p><a href="about.html">Get to know the company</a></div></div></div></section>'

def hvac_services():
 cards=[]
 for i,p in enumerate(featured):
  active=i==0
  cards.append(f'<article class="service-carousel-card" data-service-card="{i}" data-service-slot="{i}"'+(' hidden' if i>2 else '')+f'><div class="service-carousel-media">{im("images/"+p["image"],p["alt"])}</div><div class="service-carousel-copy"><span class="service-carousel-category">{e(p["category"])}</span><h3>{e(p["name"])}</h3><div class="service-carousel-detail"'+(' hidden' if not active else '')+f'><p>{e(p["summary"])}</p><a class="btn secondary" href="{e(p["slug"])}.html">Explore this service</a></div></div><button class="service-carousel-select" type="button" data-service-select="{i}" aria-label="Feature {e(p["name"])}"'+(' hidden' if active else '')+'></button></article>')
 dots=''.join(f'<button type="button" data-service-dot="{i}" aria-label="Show {e(p["name"])}" aria-pressed="{str(i==0).lower()}"><span></span></button>' for i,p in enumerate(featured))
 return f'<section class="hvac-section hvac-dark hvac-services" id="home-services"><div class="container"><div class="service-carousel" data-service-carousel role="region" aria-roledescription="carousel" aria-label="Featured HVAC services"><div class="service-carousel-head reveal"><div><span class="hvac-kicker">Heating, cooling and air quality</span><h2>HVAC services</h2><p>Comfort solutions for homes, buildings and businesses.</p></div><div class="service-carousel-nav"><span data-service-count aria-live="polite">01 / {len(featured):02}</span><button type="button" data-service-prev aria-label="Previous service">‹</button><button type="button" data-service-next aria-label="Next service">›</button></div></div><div class="service-carousel-track" data-service-track>{"".join(cards)}</div><div class="service-carousel-footer"><div class="service-carousel-dots" aria-label="Choose a service">{dots}</div><a class="link-underline" href="services.html">View all HVAC services</a></div></div></div></section>'

def hvac_client_focus():
 return f'<section class="hvac-section hvac-white audience-editorial" id="home-comfort"><div class="container"><div class="hvac-center-title reveal"><span class="hvac-kicker">For every circumstance</span><h2>Comfort for every space.</h2><p>Explore solutions for the spaces you live and work in.</p></div><div class="audience-editorial-grid"><article class="audience-editorial-card reveal">{im("images/home.webp","Illustrative residential outdoor heat pump")}<div class="audience-editorial-copy"><span class="eyebrow">Homes &amp; families</span><h3>Residential HVAC.</h3><p>Heating, cooling, maintenance and indoor air quality for residential spaces.</p><a href="services.html?category=Residential#service-catalogue" class="btn secondary">Residential HVAC services</a></div></article><article class="audience-editorial-card reveal">{im("images/industrial-cooling-towers.webp","Illustrative commercial rooftop cooling equipment")}<div class="audience-editorial-copy"><span class="eyebrow">Commercial properties</span><h3>Commercial HVAC.</h3><p>HVAC equipment and ventilation for commercial buildings and workspaces.</p><a href="services.html?category=Commercial#service-catalogue" class="btn secondary">Commercial HVAC services</a></div></article></div><div class="audience-process reveal"><div><span>01</span><div><strong>Assess the system</strong><p>Identify comfort and system needs.</p></div></div><div><span>02</span><div><strong>Explain options</strong><p>Review equipment and service scope.</p></div></div><div><span>03</span><div><strong>Schedule service</strong><p>Agree on next steps and timing.</p></div></div></div></div></section>'

def hvac_projects():
 examples=projects[:4]
 tabs=''.join(f'<button class="hvac-case-card" type="button" role="tab" id="hvacproject-tab-{i}" aria-controls="hvacproject-panel-{i}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}"><span class="case-number">0{i+1}</span><strong>{e(m["title"])}</strong><small>{e(m["summary"])}</small><span class="case-visual-label">View project</span></button>' for i,m in enumerate(examples))
 panels=''.join(f'<article class="hvac-case-preview" role="tabpanel" id="hvacproject-panel-{i}" aria-labelledby="hvacproject-tab-{i}"'+(' hidden' if i else '')+f'>{im("images/"+m["image"],"Illustrative HVAC project photography")}<div class="hvac-case-preview-copy"><span class="eyebrow">Illustrative only</span><h3>{e(m["title"])}</h3><p>{e(m["category"])}</p><a class="btn secondary" href="project-{e(m["slug"])}.html">View project</a></div></article>' for i,m in enumerate(examples))
 return f'<section class="hvac-section hvac-warm" id="home-projects"><div class="container">{hvac_section_title("Our work","Projects in context.","Sample project concepts; no completed work or outcomes are claimed.","projects.html","All projects")}<div class="hvac-case-display reveal" data-tabset><div class="hvac-case-tabs" role="tablist" aria-label="Select a project">{tabs}</div><div class="hvac-case-previews">{panels}</div></div></div></section>'

def hvac_technicians():
 roles=cfg['teamRoles']
 def profile(r,featured=False):
  url=f'technician-profile.html?role={quote(r["title"])}'
  label="Featured profile" if featured else "HVAC team role"
  return f'<article class="team-editorial-profile reveal{" team-editorial-featured" if featured else ""}" data-team-role="{e(r["title"])}"><div class="team-editorial-photo">{im(r["image"],r["alt"])}<span>Illustrative equipment / service image</span></div><div class="team-editorial-copy"><span class="team-editorial-label">{label}</span><h3 tabindex="-1">{e(r["title"])}</h3><p class="team-editorial-summary">{e(r["summary"])}</p><p class="team-editorial-description">{e(r["description"])}</p><div class="team-editorial-actions"><button class="team-editorial-select" type="button" data-team-select aria-controls="team-feature-display" aria-label="Feature {e(r["title"])}" hidden>Select profile <span aria-hidden="true">↗</span></button><a class="team-editorial-link" href="{url}" aria-label="View profile of {e(r["title"])}">View profile <span aria-hidden="true">↗</span></a></div></div></article>'
 return f'<section class="hvac-section hvac-white team-editorial" id="home-team" data-team-showcase><div class="container"><div class="team-editorial-heading reveal"><div><span class="hvac-kicker">Our HVAC team</span><h2>Meet our technicians</h2><p>Hands-on expertise. Thoughtful service.</p></div><a class="btn dark" href="team.html">Meet the whole team</a></div><div class="team-editorial-grid"><div class="team-feature-slot" id="team-feature-display" role="region" aria-label="Featured technician profile">{profile(roles[0],True)}</div><div class="team-editorial-stack" aria-label="Choose another technician role">{"".join(profile(r) for r in roles[1:])}</div></div><p class="team-selection-status" aria-live="polite" data-team-status>Featured profile: {e(roles[0]["title"])}</p><div class="team-editorial-footer reveal"><p>Illustrative technician roles. Illustrative images do not depict actual staff.</p><a class="link-underline" href="contact.html">Schedule service</a></div></div></section>'

def hvac_principles():
 items=cfg['principles']
 cards=''.join(f'<article class="hvac-review-card" data-quote-card="{i}" data-position="{0 if i==0 else (1 if i==1 else -1)}"><div class="hvac-review-top"><span class="hvac-review-avatar">{e(initials)}</span><div><strong>{e(testimonial_attribution)}</strong><small>{e(testimonial_disclaimer)}</small></div></div><h3>{e(x["title"])}</h3><p>{e(x["text"])}</p><span class="quote-symbol" aria-hidden="true">“</span></article>' for i,x in enumerate(items))
 return f'<section class="hvac-section hvac-warm hvac-principle" id="home-testimonials"><div class="container"><div class="hvac-center-title reveal"><span class="hvac-kicker">Customer care</span><h2>Customer care principles</h2><p>{e(testimonial_intro)}</p></div><div class="hvac-quote-deck reveal" data-quote-deck><div class="hvac-quote-stage">{cards}</div><div class="hvac-quote-controls"><button class="motion-icon" type="button" data-quote-prev aria-label="Previous principle">‹</button><span data-quote-position aria-live="polite">01 / {len(items):02}</span><button class="motion-icon" type="button" data-quote-next aria-label="Next principle">›</button></div></div></div></section>'

def blog_meta(a):
 words=sum(len((h+" "+t).split()) for h,t in a["sections"])
 return f'<span class="hvac-blog-meta"><span>{e(a["category"])}</span><span>{max(1,(words+199)//200)} min read</span></span>'

def hvac_insights(show_all=True):
 items=cfg.get('blogArticles',[])[:4]
 if not items:return ''
 a=items[0]
 featured=f'<article class="hvac-blog-feature reveal"><a class="hvac-blog-photo" href="insight-{e(a["slug"])}.html">{im("images/"+a["image"],a["alt"])}<span class="hvac-blog-feature-label">Featured article</span></a><div class="hvac-blog-feature-copy">{blog_meta(a)}<h3><a href="insight-{e(a["slug"])}.html">{e(a["title"])}</a></h3><p>{e(a["summary"])}</p><a class="hvac-blog-read" href="insight-{e(a["slug"])}.html" aria-label="Read article: {e(a["title"])}">Read article</a></div></article>'
 rows=''.join(f'<article class="hvac-blog-row reveal"><a class="hvac-blog-thumb" href="insight-{e(x["slug"])}.html">{im("images/"+x["image"],x["alt"])}</a><div>{blog_meta(x)}<h3><a href="insight-{e(x["slug"])}.html">{e(x["title"])}</a></h3><a class="hvac-blog-read" href="insight-{e(x["slug"])}.html" aria-label="Read article: {e(x["title"])}">Read article</a></div></article>' for x in items[1:])
 all_link='<a class="btn secondary" href="blog.html#home-insights">View all articles</a>' if show_all else ""
 return f'<section class="hvac-section hvac-dark hvac-blog-edition" id="home-insights"><div class="container"><div class="hvac-blog-heading reveal"><div><span class="hvac-kicker">The {e(firm)} journal</span><h2>HVAC insights live here</h2><p>Practical guidance for comfort, equipment and maintenance.</p></div>{all_link}</div><div class="hvac-blog-grid">{featured}<div class="hvac-blog-latest"><h3 class="hvac-blog-latest-title">More from the journal</h3>{rows}</div></div></div></section>'

def hvac_contact():
 opts=''.join(f'<option>{e(p["name"])}</option>' for p in services)
 icons={
  'phone':'<path d="M5 3h4l2 5-3 2a13 13 0 0 0 6 6l2-3 5 2v4c0 1-1 2-2 2A18 18 0 0 1 3 5c0-1 1-2 2-2Z"/>',
  'email':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 7 9-7"/>',
  'hours':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'}
 def info(name,label,value):
  return f'<div class="review-contact-line"><span class="review-contact-icon"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</svg></span><div><span>{label}</span><strong>{value}</strong></div></div>'
 return f"""<section class="hvac-section hvac-dark review-contact-section" id="contact-request"><div class="review-contact-background" aria-hidden="true">{im('images/fans.webp','')}</div><div class="container review-contact-layout"><div class="review-contact-copy reveal"><span class="hvac-kicker">Get in touch</span><h2>Schedule your<br>HVAC service</h2><p>Tell us about your heating or cooling concern. Preview the service request process below.</p><div class="review-contact-details">{info('phone','Phone',phone_display())}{info('email','Email',email_display())}{info('hours','Availability',hours_display())}</div><small>Sample contact details · Fictional HVAC template</small><figure class="contact-preview-photo">{im("images/service-commercial-hvac-repair.webp","Illustrative technician reviewing commercial HVAC equipment")}</figure></div><form class="contact-card review-contact-form reveal" id="contactForm"><h3>Request HVAC Service</h3><p>Fill out the form below to preview a service request.</p><div class="review-form-divider"></div><div class="form-grid"><label class="field"><span class="review-field-label">Full name *</span><input name="name" required autocomplete="name" placeholder="Your full name *"></label><label class="field"><span class="review-field-label">Phone (optional)</span><input name="phone" type="tel" autocomplete="tel" placeholder="Phone number"></label><label class="field full"><span class="review-field-label">Email address *</span><input name="email" type="email" required autocomplete="email" placeholder="you@example.com *"></label><label class="field full"><span class="review-field-label">Service type *</span><select name="area" required><option value="">Choose service *</option>{opts}<option>Other</option></select></label><label class="field"><span class="review-field-label">Property type</span><select name="clientType" aria-label="Property type"><option>Residential</option><option>Commercial</option><option>Other</option></select></label><label class="field"><span class="review-field-label">Property location</span><input name="region" autocomplete="address-level2" placeholder="City / region"></label><label class="field"><span class="review-field-label">Preferred appointment date</span><input name="date" type="date" aria-label="Preferred appointment date"></label><label class="field"><span class="review-field-label">Preferred contact method</span><select name="method" aria-label="Preferred contact method"><option>Email</option><option>Phone</option></select></label><label class="field full"><span class="review-field-label">General message</span><textarea name="message" placeholder="Tell us about your situation…"></textarea></label></div><p class="review-demo-note">Demo form: no information is sent or stored. Do not enter confidential information.</p><label class="consent"><input type="checkbox" required><span>I understand this is a demonstration and no real service appointment is created.</span></label><p class="review-form-notice"><a href="terms.html">Disclaimer</a> | <a href="privacy.html">Privacy policy</a></p><button class="btn" type="submit">Request HVAC Service</button><div class="form-error" id="formError" hidden role="alert">Please complete the required fields and consent.</div><div class="receipt" id="formReceipt" hidden role="status" tabindex="-1"></div></form></div></section>"""

def classic_hero():
 return f"""<section class="hero classic-hero" id="home">{im("images/hero-hvac.webp","Illustrative HVAC technician inspecting an outdoor heat pump beside a modern home","hero-media","eager")}<div class="container hero-content"><div><div class="eyebrow">Heating • ventilation • air conditioning</div><h1><span class="line"><span style="--delay:.08s">Comfort in</span></span><span class="line"><span class="accent" style="--delay:.18s">every season.</span></span><span class="line"><span style="--delay:.28s">Reliability in action.</span></span></h1><p class="lead">Professional heating, cooling and indoor air quality solutions for your home or commercial space.</p><div class="hero-actions"><a class="btn" href="contact.html">Request HVAC Service</a><a class="btn secondary" href="services.html">Explore our services</a></div></div><div class="hero-aside"><b>Our perspective</b>We put comfort first: understand the system, explain options and plan appropriate service.</div></div><div class="home-metrics hero-metrics" role="group" aria-label="Comfort at a glance"><div class="container metrics-ribbon"><div class="metrics-intro"><span>Our approach</span><strong>Comfort at a glance.</strong></div><div class="metrics-items">{''.join(f'<div class="metrics-item"><div class="metrics-number"><strong data-count="{e(x["value"])}">{e(x["value"])}</strong></div><span>{e(x["label"])}</span></div>' for x in cfg["statHighlights"])}</div></div></div></section>"""

def team_directory():
 roles=cfg['teamRoles']
 items=''.join(f'<article class="directory-profile reveal"><a class="directory-portrait" href="technician-profile.html?role={quote(r["title"])}" aria-label="View {e(r["title"])} profile">{im(r["image"],r["alt"])}<span>Illustrative equipment photography</span></a><div class="directory-copy"><span class="directory-label">Profile placeholder</span><h3>{e(r["title"])}</h3><p class="directory-summary">{e(r["summary"])}</p><p>{e(r["description"])}</p><a class="btn" href="technician-profile.html?role={quote(r["title"])}">View profile</a></div></article>' for r in roles)
 return f'<section class="hvac-section hvac-dark directory-section" id="technician-directory"><div class="container"><div class="directory-heading reveal"><div><span class="hvac-kicker">Technician profiles</span><h2>Meet our technicians</h2></div><p>People, equipment and service. Illustrative service photographs and role placeholders; not actual staff.</p></div><div class="directory-grid">{items}</div></div></section>'

def individual_technician_profiles():
 roles=cfg['teamRoles']
 panels=[]
 for i,r in enumerate(roles):
  name=r.get('name') or '[Technician name]'
  phone=r.get('phone')
  phone_html=f'<a href="tel:{e("".join(c for c in phone if c.isdigit() or c=="+"))}">{e(phone)}</a>' if phone else phone_display()
  direct_email=r.get('email')
  mail_html=f'<a href="mailto:{e(direct_email)}">{e(direct_email)}</a>' if direct_email else email_display()
  label='Direct phone' if phone else 'Sample company phone'
  mail_label='Direct email' if direct_email else 'Sample company email'
  panels.append(f'<article class="individual-profile-layout" data-technician-profile="{e(r["title"])}"'+(' hidden' if i else '')+f'><figure class="individual-profile-portrait">{im(r["image"],r["alt"])}<figcaption>Illustrative service imaging, not actual staff</figcaption></figure><div class="individual-profile-copy"><span class="hvac-kicker">Technician profile</span><h2>{e(name)}</h2><p class="individual-profile-role">{e(r["title"])}</p><div class="individual-profile-contacts"><div><span>{e(label)}</span><strong>{phone_html}</strong></div><div><span>{e(mail_label)}</span><strong>{mail_html}</strong></div></div><h3>Professional overview</h3><p class="individual-profile-summary">{e(r["summary"])}</p><p>{e(r["description"])}</p><p class="individual-profile-note">Profile placeholder. Verified experience, qualifications and service focus can be added before launch.</p><div class="individual-profile-actions"><a class="btn dark" href="contact.html">Request HVAC Service</a><a class="btn secondary" href="team.html#technician-directory">View all technicians</a></div></div></article>')
 return f'<section class="section light individual-profile-section" id="individual-profile"><div class="container">{"".join(panels)}</div></section>'

def blog_index():
 items=cfg.get('blogArticles',[])
 page_count=(len(items)+5)//6
 cards=''.join(f'<article class="blog-index-card" data-blog-item><a class="blog-index-photo" href="insight-{e(a["slug"])}.html">{im("images/"+a["image"],a["alt"])}</a><div class="blog-index-copy">{blog_meta(a)}<h3><a href="insight-{e(a["slug"])}.html">{e(a["title"])}</a></h3><p>{e(a["summary"])}</p><a class="blog-index-link" href="insight-{e(a["slug"])}.html" aria-label="Read article: {e(a["title"])}">Read article</a></div></article>' for a in items)
 nums=''.join(f'<button type="button" data-blog-page="{i}" aria-label="Page {i+1}">{i+1}</button>' for i in range(page_count))
 return f'<section class="hvac-section hvac-warm blog-index-section" id="home-insights" data-blog-index><div class="container"><div class="blog-index-heading"><div><span class="hvac-kicker">The {e(firm)} journal</span><h2 tabindex="-1" data-blog-heading>Explore our blog</h2><p>Helpful perspectives and practical starting points for the decisions that matter.</p></div><p data-blog-status aria-live="polite">{len(items)} articles</p></div><div class="blog-index-grid">{cards}</div><nav class="blog-pagination" data-blog-pagination hidden aria-label="Blog page navigation"><button type="button" data-blog-prev aria-label="Previous blog page">‹</button>{nums}<button type="button" data-blog-next aria-label="Next blog page">›</button></nav></div></section>'

# Shared HVAC navigation, category filters and service request components.
categories=list(dict.fromkeys(p["category"] for p in services))
def header(current):
 top=[('index.html','Home'),('about.html','About Us')]
 tail=[('maintenance-plans.html','Maintenance Plans'),('projects.html','Projects'),('blog.html','Blog'),('faqs.html','FAQs'),('service-areas.html','Service Areas'),('contact.html','Contact Us')]
 menu=link('services.html','All HVAC services',current)+''.join(link('services.html?category='+quote(c)+'#service-catalogue',c,current) for c in categories)
 return f'{topbar()}<header class="site-header"><div class="container nav-inner">{brand()}<nav class="nav" id="siteNav" aria-label="Main navigation">{"".join(link(f,n,current) for f,n in top)}<div class="drop"><button type="button" class="nav-control" aria-expanded="false" aria-controls="serviceMenu">HVAC Services <span aria-hidden="true">⌄</span></button><div class="drop-menu" id="serviceMenu">{menu}</div></div>{"".join(link(f,n,current) for f,n in tail)}</nav><a class="btn secondary" href="contact.html">Request HVAC Service</a><button class="menu-button" aria-controls="siteNav" aria-expanded="false">Menu</button></div></header>'
def service_cards(items,filterable=False):
 filters='<div class="filter-row" data-filter-group="serviceGrid"><button type="button" data-filter="all" aria-pressed="true">All services</button>'+''.join(f'<button type="button" data-filter="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in categories)+'</div>' if filterable else ''
 out=''.join(f'<article class="service-card reveal" data-category="{e(p["category"])}"><a class="photo" href="{e(p["slug"])}.html" aria-label="View {e(p["name"])}">{im("images/"+p["image"],p["alt"])}</a><div class="card-copy"><span class="category">{e(p["category"])} · {"Availability to confirm" if p["optional"] else "Sample service"}</span><h3>{e(p["name"])}</h3><p>{e(p["summary"])}</p><a class="link-underline" href="{e(p["slug"])}.html">Explore service</a></div></article>' for p in items)
 return filters+f'<div class="service-grid" id="serviceGrid">{out}</div>'
def process_panel():
 return '<div class="process"><article class="reveal"><span>01 / Assess</span><h3>Understand.</h3><p>Discuss the equipment, symptoms and needs of the space.</p></article><article class="reveal"><span>02 / Explain</span><h3>Review options.</h3><p>Clarify the professional service scope and relevant equipment choices.</p></article><article class="reveal"><span>03 / Schedule</span><h3>Plan service.</h3><p>Confirm availability, approval and next steps before work begins.</p></article></div>'
def area_intro():
 return f'<section class="hvac-section hvac-white" id="home-service-areas"><div class="container split"><div class="copy reveal"><span class="hvac-kicker">Service coverage</span><h2>Comfort closer to home.</h2><p>Residential and commercial service area information is configurable. Add verified cities and surrounding communities when adapting this template.</p><p class="notice">[CITIES / REGIONS SERVED] · Coverage and availability to confirm.</p><a class="btn dark" href="service-areas.html">Explore service areas</a></div><div class="image-frame wide">{im("images/building-rooftop-ac.webp","Illustrative building with rooftop HVAC equipment")}</div></div></section>'
def service_feature():
 values=[
  ("✓","Clear service communication","Understand the proposed service scope and options before approving work."),
  ("◎","System-focused care","Discuss equipment, building use and indoor comfort needs."),
  ("◇","Residential & commercial","Explore appropriate solutions for homes and business properties."),
  ("↻","Preventive maintenance","Plan seasonal checks and assess equipment condition."),
  ("▤","Energy-aware options","Consider efficient compatible equipment and operating conditions."),
  ("＋","Customer-focused support","Confirm service needs, availability and next steps with the provider.")]
 cards=''.join(f'<article><span aria-hidden="true">{icon}</span><div><h3>{e(title)}</h3><p>{e(desc)}</p></div></article>' for icon,title,desc in values)
 process=[("Request & discuss","Share your equipment and comfort concerns."),("Inspect & diagnose","A qualified professional assesses the system and explains findings."),("Review & approve","Review options and approve the work before service begins."),("Service & handover","Confirm agreed work, appropriate testing and follow-up guidance.")]
 timeline=''.join(f'<article><span>{i+1:02}</span><h3>{e(title)}</h3><p>{e(desc)}</p></article>' for i,(title,desc) in enumerate(process))
 return f'<section class="hvac-section hvac-white integrated-trust" id="home-why"><div class="container"><div class="split"><div class="image-frame wide">{im("images/service-ductwork-installation.webp","Illustrative HVAC ductwork installation")}</div><div class="copy reveal"><span class="hvac-kicker">Why choose us</span><h2>Thoughtful service at every step.</h2><p>Explore practical installation, diagnostics and repair with clear communication and attention to your comfort needs.</p><a class="btn dark" href="air-conditioning-repair.html">Explore repair services</a></div></div><div class="hvac-benefits-grid reveal">{cards}</div><div class="process-intro" id="home-process"><span class="hvac-kicker">How service works</span><h2>Clear steps. Considered solutions.</h2><p>Actual procedures vary by the service and equipment.</p></div><div class="home-process-timeline reveal">{timeline}</div></div></section>'

def plans_section(home=False):
 return f'<section class="hvac-section hvac-warm" id="home-plans"><div class="container">{hvac_section_title("Preventive care","Maintenance plans","Illustrative plans only. Confirm actual scope, availability and pricing.","maintenance-plans.html","Compare plans")}<div class="maintenance-feature reveal"><figure>{im("images/service-furnace-maintenance.webp","Illustrative technician replacing a furnace air filter")}</figure><div><span class="hvac-kicker">Heating &amp; cooling system care</span><h3>Prepare for every season.</h3><p>Preventive maintenance helps identify issues, maintain airflow and plan appropriate repairs. Residential and commercial visit frequency depends on the equipment, environment, manufacturer guidance and confirmed service scope.</p></div></div>{advisory_cards("#contact-request" if home else "contact.html#contactForm")}</div></section>'
def request_form():
 opts=''.join(f'<option value="{e(p["name"])}">{e(p["name"])}</option>' for p in services)
 return f'''<form class="contact-card reveal" id="contactForm"><h3>Request HVAC Service</h3><p class="muted">Demo only: no entry is transmitted or stored.</p><div class="form-grid">
 <label class="field">Full name *<input name="name" required autocomplete="name" placeholder="Your name"></label>
 <label class="field">Phone number *<input name="phone" type="tel" required autocomplete="tel" placeholder="Phone number"></label>
 <label class="field full">Email address *<input name="email" type="email" required autocomplete="email" placeholder="you@example.com"></label>
 <label class="field full">Service type *<select name="area" required><option value="">Choose service</option>{opts}<option>Other</option></select></label>
 <label class="field">Property type<select name="clientType"><option>Residential</option><option>Commercial</option><option>Other</option></select></label>
 <label class="field">Property location<input name="region" autocomplete="address-level2" placeholder="City / region"></label>
 <label class="field">Preferred appointment date<input name="date" type="date"></label>
 <label class="field">Preferred contact method<select name="method"><option>Email</option><option>Phone</option></select></label>
 <label class="field full">Message / HVAC problem<textarea name="message" placeholder="Describe the issue; avoid sensitive information."></textarea></label>
 </div><label class="consent"><input type="checkbox" required><span>I understand this is a demonstration. No actual service request will be sent.</span></label>
 <p class="form-note"><a href="privacy.html">Privacy</a> · <a href="terms.html">Demo disclaimer</a></p><button type="submit" class="btn">Request HVAC Service</button>
 <div class="form-error" id="formError" hidden role="alert">Complete all required fields and consent.</div><div class="receipt" id="formReceipt" hidden role="status" tabindex="-1"></div></form>'''
def project_cards():
 filters='<div class="filter-row" data-filter-group="projectGrid"><button data-filter="all" aria-pressed="true">All projects</button><button data-filter="Residential" aria-pressed="false">Residential</button><button data-filter="Commercial" aria-pressed="false">Commercial</button></div>'
 cards=''.join(f'<article class="matter reveal" data-category="{e(p["category"])}"><a class="project-photo" href="project-{e(p["slug"])}.html">{im("images/"+p["image"],"Illustrative HVAC project photography")}</a><div class="label">Illustrative sample · {e(p["category"])}</div><h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p><a class="link-underline" href="project-{e(p["slug"])}.html">View project example</a></article>' for p in projects)
 return filters+f'<div class="project-grid" id="projectGrid">{cards}</div>'
def service_related(p,n=4):
 return sorted((x for x in services if x!=p),key=lambda x:(x["category"]!=p["category"],x["image"]!=p["image"]))[:n]
def service_detail(p):
 related=service_related(p)
 links=''.join(f'<a href="{e(x["slug"])}.html">{e(x["name"])}</a>' for x in related)
 tags=''.join(f'<li>{e(t)}</li>' for t in p['signs'])
 steps=''.join(f'<li>{e(t)}</li>' for t in p['steps'])
 supporting=related[0] if related else p
 local_faq=[(f'How do I ask about {p["name"].lower()}?',f'Describe your equipment, property type and concern when requesting service. The service provider must confirm availability and scope.'),('What happens during the service visit?',p['steps'][1]+'. The actual provider should explain findings and obtain approval before agreed work.'),('Are pricing and warranties confirmed?','No. Service scope, availability, price and warranty terms must be provided by the actual HVAC company.')]
 return inner(p['name'],p['summary'],p['image'],crumb=True)+f'''<section class="section light"><div class="container detail-layout"><article class="reveal"><span class="eyebrow">{e(p['category'])} · Configurable service</span><h2>{e(p['name'])}</h2><p class="hvac-blog-article-intro">{e(p['summary'])}</p><p>This service description is an illustrative template. The provider should verify equipment compatibility, trade qualifications and actual service scope before accepting work.</p><figure class="image-frame wide">{im("images/"+supporting["image"],supporting["alt"])}<figcaption class="image-caption">Related illustrative HVAC equipment.</figcaption></figure><h3>When to request this service</h3><ul>{tags}</ul><h3>Our service process</h3><ol>{steps}</ol><h3>Equipment and applicability</h3><p>Intended service category: {e(p['category'])}. Confirm system type, installation conditions, local requirements and whether the service is offered at your property.</p><h3>Benefits of a professional visit</h3><p>Understand equipment condition, get clear explanations of options and plan the approved work with the provider. No performance, savings or outcome is guaranteed.</p><div class="notice">{"Optional service: availability must be confirmed." if p["optional"] else "Sample service: actual availability and scope must be confirmed."}</div><h3>Questions about this service</h3>{faq(local_faq,'servicefaq')}<p><a class="btn dark" href="contact.html?area={quote(p['name'])}#contactForm">Request HVAC Service</a></p></article><aside class="aside"><h3>HVAC services</h3>{links}<a class="btn" href="contact.html?area={quote(p['name'])}#contactForm">Request this service</a><p><a href="services.html">View all HVAC services</a></p></aside></div></section>'''+cta()
# Generate all HTML pages from configuration, HVAC content only.
(D/'css'/'theme.css').write_text(theme_css())
sections={'services':hvac_services(),'about':hvac_about(),'audience':hvac_client_focus()+service_feature(),'projects':hvac_projects(),'team':hvac_technicians(),'principles':hvac_principles(),'insights':hvac_insights(),'faq':f'<section class="hvac-section hvac-white" id="home-faq"><div class="container hvac-faq-layout"><div>{hvac_section_title("Questions answered","Frequently asked questions.","Find helpful starting points for your comfort needs.")}<a class="btn dark" href="faqs.html#questions">All questions</a></div>{faq(FAQ[:6],"homefaq")}</div></section>','plans':plans_section(True),'areas':area_intro()}
home=classic_hero()+''.join(sections[key] for key in cfg['homepageSectionOrder'])+hvac_contact()+mapsection()
page('index.html','Heating & Cooling for Every Season','Premium HVAC website concept with heating, cooling, ventilation, maintenance, projects and service requests.',home)
about_body=inner('About our company','Thoughtful service. Year-round comfort.','interior.webp')+f'''<section class="section light about-story" id="our-story"><div class="container about-story-grid"><div class="about-story-copy"><span class="hvac-kicker">Our story</span><h2>Comfort begins with understanding.</h2><p class="about-story-lead">AeroVale is an illustrative HVAC company concept designed by Nice Digitals Templates.</p><p>Heating, ventilation and air conditioning deserve practical planning, clear communication and attention to the needs of the building.</p><div class="about-story-note"><strong>Built around comfort.</strong><p>Company history, verified years of experience, licenses, insurance, qualifications, awards and actual staff details are configurable. No unverified credentials or achievements are claimed.</p></div><div class="about-story-actions"><a class="btn dark" href="team.html">Meet the team</a><a class="btn secondary" href="services.html">Explore services</a></div></div><div class="about-story-visual"><figure class="about-story-photo">{im("images/service-commercial-hvac-repair.webp","Illustrative technician examining a commercial HVAC system")}<figcaption>Thoughtful workmanship. Clear direction.</figcaption></figure><div class="about-story-glass"><div class="about-story-monogram">A·V</div><div><span class="hvac-kicker">Our approach</span><h3>Comfort comes first.</h3><p>Assess, explain and plan the appropriate service.</p></div></div></div></div></section><section class="section light"><div class="container">{heading("Company values","Clarity and care in every decision.")}<div class="values-grid"><article><span class="eyebrow">Mission</span><h3>Comfort with confidence.</h3><p>Help people understand their heating, cooling and indoor air quality needs and make informed equipment and maintenance decisions.</p></article><article><span class="eyebrow">Vision</span><h3>Thoughtful service, lasting value.</h3><p>Put clear communication, appropriate professional service and careful attention to each building at the center of the customer experience.</p></article></div></div></section><section class="section dark-section"><div class="container">{heading("Our process","A straightforward service process.")}{process_panel()}</div></section>'''+cta()
page('about.html','About our company','Learn about the fictional HVAC company concept, approach and service values.',about_body)
page('services.html','HVAC services','Explore the complete configurable HVAC service catalogue.',inner('HVAC services','Heating, cooling, indoor air quality and commercial systems.','commercial.webp')+f'<section class="section light" id="service-catalogue"><div class="container">{heading("Service catalogue","Find the right HVAC service.",f"{len(services)} configurable service examples. Actual availability must be verified.")}{service_cards(services,True)}</div></section>'+cta())
for p in services:page(p['slug']+'.html',p['name'],p['summary'],service_detail(p))
page('service-detail.html','Service detail template','Reusable service detail layout.',service_detail(services[0]))
page('team.html','Our technicians','Configurable HVAC technician role profiles.',inner('Our technicians','Illustrative profiles of the roles behind HVAC service.','service-commercial-hvac-diagnostics.webp')+team_directory()+cta())
page('technician-profile.html','Technician profile','Configurable technician role profile with contact details and service overview.',inner('Technician profile','People, equipment and thoughtful service.','service-heating-system-repair.webp')+individual_technician_profiles()+cta())
page('maintenance-plans.html','Maintenance plans','Illustrative preventive care plans for HVAC systems.',inner('Maintenance plans','Plan seasonal inspections and preventive care.','service-heating-system-maintenance.webp')+plans_section()+f'<section class="section dark-section"><div class="container">{heading("Maintenance visits","A planned approach to comfort.")}{process_panel()}</div></section><section class="section light"><div class="container narrow">{heading("Plan questions","Maintenance FAQs.")}{faq(FAQ[2:5],"planfaq")}</div></section>'+cta('Schedule your maintenance visit.'))
page('projects.html','Projects / Our work','Filterable sample HVAC project concepts. No completed project is represented.',inner('Projects / Our work','Illustrative installations, maintenance and system upgrades.','rooftop.webp')+f'<section class="section light"><div class="container">{heading("Project portfolio","Sample HVAC project concepts.","Illustrative images show potential project types, not verified completed company projects.")}{project_cards()}</div></section>'+cta())
for p in projects:
 service=next(x for x in services if x['slug']==p['service'])
 gallery_service=service if service['image']!=p['image'] else next(x for x in services if x['category']==service['category'] and x['image']!=p['image'])
 body=inner(p['title'],'Illustrative project concept, not actual completed work.',p['image'])+f'''<section class="section light"><div class="container detail-layout"><article class="reveal"><span class="eyebrow">{e(p['category'])} · Sample project</span><h2>Project scope.</h2><p>{e(p['summary'])}</p><div class="project-gallery"><figure>{im('images/'+gallery_service["image"],gallery_service["alt"])}<figcaption>Related illustrative HVAC equipment, not actual completed work.</figcaption></figure></div><h3>Illustrative work and equipment considerations</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in service["steps"])}</ul><p class="notice">Project location, equipment models, completion dates and outcomes require verified information.</p><a class="btn dark" href="{e(service['slug'])}.html">Explore related service</a></article><aside class="aside"><h3>Related projects</h3><a href="projects.html">All projects</a><a href="{e(service['slug'])}.html">{e(service['name'])}</a><a class="btn" href="contact.html?area={quote(service['name'])}#contactForm">Request HVAC Service</a></aside></div></section>'''+cta()
 page('project-'+p['slug']+'.html',p['title'],p['summary'],body)
page('service-areas.html','Service areas','Configurable location and HVAC service coverage information.',inner('Service areas','City and region coverage to be confirmed.','home.webp')+area_intro()+f'<section class="section light"><div class="container"><div class="team-tiles"><article><h3>[CITY / REGION]</h3><p>Residential and commercial availability to confirm.</p><a class="link-underline" href="service-area-detail.html">View location template</a></article><article><h3>[NEARBY COMMUNITIES]</h3><p>Verified coverage and service hours to be added.</p><a class="link-underline" href="contact.html">Ask about coverage</a></article></div></div></section>'+f'<section class="section light"><div class="container narrow">{heading("Coverage questions","Service area FAQs.")}{faq([( "Which areas do you serve?", "Add verified cities and communities before launching; contact the provider to confirm coverage."), ("Do you serve homes and businesses?", "Residential and commercial service availability depends on confirmed local coverage and equipment."), ("How do I check service availability?", "Tell us your property location and service need through the request form; the actual provider must confirm availability.")],"areafaq")}<a class="btn dark" href="contact.html">Request local HVAC service</a></div></section>'+mapsection())
category_links=''.join(f'<li><a class="link-underline" href="services.html?category={quote(c)}#service-catalogue">{e(c)}</a></li>' for c in categories)
page('service-area-detail.html','Service area detail','Reusable location page for verified HVAC coverage.',inner('Service area details','[Verified city or service region]','home.webp')+f'<section class="section light"><div class="container detail-layout"><article><h2>[Verified city / region]</h2><p>Enter actual residential and commercial coverage details, service availability and nearby communities.</p><div class="image-frame wide">{im("images/home.webp","Illustrative residential HVAC equipment")}</div><h3>HVAC service categories</h3><ul>{category_links}</ul><p>Do not claim service coverage before it is verified.</p></article><aside class="aside"><h3>Contact</h3>{phone_display()}<a class="btn" href="contact.html">Request HVAC Service</a></aside></div></section>'+mapsection())
page('blog.html','HVAC blog','Explore practical heating, cooling, maintenance and indoor air quality articles.',inner('HVAC blog','Practical starting points for comfort and equipment care.','thermostat.webp')+blog_index()+cta())
for a in cfg['blogArticles']:
 content=''.join(f'<h2>{e(h)}</h2><p>{e(t)}</p>' for h,t in a['sections'])
 related=[x for x in cfg['blogArticles'] if x!=a][:3]
 blog_related_links=''.join(f'<p><a href="insight-{e(x["slug"])}.html">{e(x["title"])}</a></p>' for x in related)
 body=inner(a['title'],a['summary'],a['image'])+f'<section class="section light"><div class="container detail-layout"><article class="reveal"><span class="eyebrow">{e(a["category"])} · Educational article</span><p class="hvac-blog-article-intro">{e(a["summary"])}</p>{content}<p class="muted">General educational information. Ask a qualified HVAC professional about your equipment.</p><a class="link-underline" href="blog.html#home-insights">Back to the blog</a></article><aside class="sidebar reveal"><h3>More from the blog</h3>{blog_related_links}<a class="btn dark" href="contact.html">Request HVAC Service</a></aside></div></section>'
 page('insight-'+a['slug']+'.html',a['title'],a['summary'],body)
page('faqs.html','HVAC FAQs','Frequently asked heating, cooling, maintenance and service request questions.',inner('FAQs','Clear answers for your comfort needs.','ductwork.webp')+f'<section class="section light" id="questions"><div class="container narrow">{heading("Answers","Frequently asked questions.")}{faq()}</div></section>'+cta())
page('contact.html','Contact us','Preview a validated HVAC service request.',inner('Contact us','Tell us about your HVAC service needs.','service-emergency-hvac-repair.webp')+f'''<section class="section light"><div class="container contact-grid"><div class="copy reveal"><div class="eyebrow">Get in touch</div><h2>Comfort starts with a conversation.</h2><p>Share the type of equipment, service needs and preferred appointment. This demo does not transmit requests or promise availability.</p><div class="contact-info"><p class="contact-demo-label">Sample contact details from the studio brief</p><div><b>Phone</b>{phone_display()}</div><div><b>Email</b>{email_display()}</div><div><b>Office</b>{address_display()}{directions_link()}</div><div><b>Business hours</b>{hours_display()}</div><div><b>Emergency</b>{e(reference_value("emergencyPhone"))} · Availability not confirmed.</div></div><div class="image-frame wide">{im("images/heat-pump.webp","Illustrative outdoor heating and cooling equipment")}</div></div>{request_form()}</div></section>'''+mapsection())
for f,title,content in [('privacy.html','Privacy notice','This demo validates entries locally and does not send or store them. Before launching a real website, configure a secure service request system and an approved privacy notice.'),('terms.html','Demo disclaimer','AeroVale is a fictional HVAC website template created by Nice Digitals Templates. Stock images, service examples, roles, locations and plans are illustrative. No verified credentials, prices, warranty, service availability or completed projects are represented.')]:
 page(f,title,content,inner(title,'Website demonstration information.','interior.webp')+f'<section class="section light"><div class="container narrow"><h2>{e(title)}</h2><p>{e(content)}</p><a href="index.html" class="link-underline">Return to homepage</a></div></section>')
credits=''.join(f'<article class="credit-item"><h3>{e(x["alt"])}</h3><p>Photo by {e(x["credit"])} · <a class="link-underline" href="{e(x["url"])}" target="_blank" rel="noopener noreferrer">Unsplash source</a></p></article>' for x in cfg["imageSources"])
generated_credits=''.join(f'<article class="credit-item"><h3>{e(x["alt"])}</h3><p>AI-generated illustrative HVAC image, OpenAI image generation.</p></article>' for x in cfg.get('generatedImageSources',[]))
page('image-credits.html','Image credits','Attribution for Unsplash stock images and the generated hero illustration.',inner('Image credits','Illustrative stock HVAC photography.','rooftop.webp')+f'<section class="section light"><div class="container narrow"><h2>Photography sources</h2><p>Images are illustrative and are not actual company work or staff. Stock photographs below are available under the <a class="link-underline" href="https://unsplash.com/license">Unsplash License</a>.</p><article class="credit-item"><h3>Homepage hero: technician and outdoor heat pump</h3><p>AI-generated illustrative photograph, created for this demo using OpenAI image generation.</p></article>{credits}<h2>Generated illustrative service images</h2>{generated_credits}</div></section>')
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{e(origin+"/"+f)}</loc></url>' for f in pages)+'</urlset>')
(D/'robots.txt').write_text('User-agent: *\nDisallow: /\n')
print(f'Generated {len(pages)} pages for {len(services)} HVAC services, {len(projects)} project examples and {len(cfg["blogArticles"])} articles.')
