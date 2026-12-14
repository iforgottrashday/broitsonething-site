"""Generates the static One Thing site into the repo root. Edit the constants/pages here and re-run:
    python3 _build/build.py
"""
import json, os, pathlib, hashlib

OUT = pathlib.Path(__file__).resolve().parent.parent  # repo root (this file lives in _build/)
ASSET_V = hashlib.md5((OUT / "assets/style.css").read_bytes() + (OUT / "assets/site.js").read_bytes()).hexdigest()[:8]
DOMAIN = "https://www.broitsonething.com"

W = "https://static.wixstatic.com/media/"
IMG = {
    "logo": "/images/one-thing-logo.png",
    "favicon": "/images/favicon.png",
    "jacket": "/images/one-thing-jacket.jpg",
    "venice": "/images/one-thing-venice.jpg",
    "chicago": "/images/one-thing-chicago.jpg",
    "share": "/images/share.jpg",
    "idfk": "/images/cover-idfk.jpg",
    "gummy": "/images/cover-gummy.jpg",
    "surprise": "/images/cover-surprise-mf.jpg",
    "everything": "/images/cover-everything-loaded.jpg",
    "hypnosis": "/images/cover-hypnosis.jpg",
    "riddim": "/images/playlist-riddim-for-djs.jpg",
    "hoodie": "https://imgproxy.fourthwall.dev/G0-g6HYp0O2cpLWW9JCM0izaWmPP6wUPLGw6pmfBX8A/w:1920/sm:1/enc/tYKRcvihyg1O_TXp/CypRKwG3y3FHs-E0/rtsZa_XHnQ7ZvnrV/6WneVHtGoc1MqzaW/0CT8EJg0NKNtsx3X/Y7KEgarpnbTPpXNI/McIkb2wvtYCKKcEE/1curjJJrOar8NbRy/cpyDpexy1jxLlMwI/Bhh_WVhcgrib44pC/sUOpNAdEFHE84vpw/2yxSa7x5Gq6D88SD/YErdVMRVxNK3lBFF/hrM_w57kmdCXSwgu/vq6QCFFzZXg.jpg",
    "tee_red": "https://imgproxy.fourthwall.dev/aVGDdw-FkLlEcLWZpgZHWp2bcXssVEOv33rYPG-J3rc/w:1920/sm:1/enc/O4Xz71yioq3PCX6h/0oP7aYXY_QhGxFqs/zm45je6gAjC1nJGF/1RzhgSqOv1cvYETI/A_DqCJyfQjLYFuSX/iT2J4qWr_rLRYjDB/zBfmkoDvpOCvD57_/LsnwnlrQCZhaMGRW/7TbtnQrFbwBSv7qL/kRouOnFnck3WtOqP/f6gUkwI90rzDF59Y/4aLgYpTOboPoSwwL/iFD_RvftrzSeBF8w/AmcKum0G5_vWLvO0/QbZMpaNKZWI.jpg",
    "mix_oct": "/images/mix-october-2026-riddim.jpg",
    "mix_wub": "/images/mix-wub-sandwich.jpg",
    "mix_swamp": "/images/mix-swampy-wubs.jpg",
    "profile": "/images/one-thing-profile.jpg",
    "bw": "/images/one-thing-bw.jpg",
}

SPOTIFY = "https://open.spotify.com/artist/4Ao6fECZ6oGkJ9uabXRJIV"
SC = "https://soundcloud.com/broitsonething"
YT = "https://www.youtube.com/@broitsonething"
IG = "https://www.instagram.com/broitsonething"
TT = "https://www.tiktok.com/@broitsonething"
TT_PINNED = "7701464530177494285"  # pinned TikTok shown on the video page
FB = "https://www.facebook.com/broitsonething"
EMAIL = "info@shawnmatthew.com"
PHONE_TEL, PHONE = "tel:15134004720", "513-400-4720"
BOOK_MAIL = f"mailto:{EMAIL}?subject=One%20Thing%20Booking%20Inquiry"

# Fourthwall store. Set SHOP_LIVE = True (below) once shop.broitsonething.com loads.
SHOP_URL = "https://shop.broitsonething.com"
SP = "https://shop.broitsonething.com/products/"
PRESAVE_URL = "https://distrokid.com/hyperfollow/onething1/surprise-mf"
SMF_SPOTIFY = "https://open.spotify.com/track/2XN13X6lu8sI5zwNmyiVwo"
DROP_ISO = "2026-12-04T00:00:00-05:00"
GHOST_PRESAVE = "https://distrokid.com/hyperfollow/onething1/ghostify"
GHOST_ISO = "2026-12-18T00:00:00-05:00"

IDFK = "https://open.spotify.com/track/3NnJxuHOIrjuUmQeSTVJSX"
GUMMY = "https://open.spotify.com/track/0lxn7jtNGoNomkbPOA1Sp9"
HYP_SPOTIFY = "https://open.spotify.com/album/7vM3bdSDQ2LKIc8Do8xraT"
HYP_APPLE = "https://music.apple.com/us/album/hypnosis/6803269518"
HYP_YT = "https://youtube.com/playlist?list=OLAK5uy_mnV-CSbpd-vK0JFch08xQiBuvO7GrNi_o"
HYP_SC = "https://soundcloud.com/broitsonething/sets/one-thing-album"
HYP_VINYL = "https://elasticstage.com/soundcloud/releases/one-thing-hypnosis-album"
HYP_BEATPORT = "https://www.beatport.com/release/hypnosis/7367413"
RIDDIM_SPOTIFY = "https://open.spotify.com/playlist/7IgwXTfnMsNa9rrYEqkp5e"
RIDDIM_SC = "https://soundcloud.com/broitsonething/sets/riddim-for-djs"
DEMO_VIDEO = "2RBPOCl12bA"
GUMMY_VIZ = "m1q0_SgkY74"
FONDUE_VIZ = "44YSc-5Hrvw"
SMF_VIZ = "tCkz0Q0ua3k"
CLICHE_VIZ = "EpRDcS7sGss"
GHOST_VIZ = "zN7tHCikMVM"
RTB_VIZ = "7gpmnQZvRqQ"
RP2_MIX = "ijeubEKpmjM"
FONDUE_SC = SC + "/one-thing-fondue-remix"
UPLOADS_PLAYLIST = "UUy11bW6ANkGrI5IAhGNUMKw"
LOGO_ZIP = "/files/One-Thing-Logo-Files.zip"
PHOTO_ZIP = "/files/One-Thing-Press-Photos.zip"

def x(url):  # external link attrs
    return f'href="{url}" target="_blank" rel="noopener"'

def sc_player(path, h=166):
    src = (f"https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/broitsonething/{path}"
           "&color=%23c6ff00&auto_play=false&hide_related=true&show_comments=false&show_user=true&show_reposts=false&visual=false")
    return f'<iframe height="{h}" scrolling="no" allow="autoplay" loading="lazy" title="One Thing on SoundCloud" src="{src}"></iframe>'

def yt(src, title):
    return (f'<div class="video"><iframe src="{src}" title="{title}" loading="lazy" '
            'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>')

NAV = [("/", "Home"), ("/music/", "Music"), ("/video/", "Video"),
       ("/presskit/", "Press Kit"), ("/merch/", "Shop"), ("/join/", "Join")]

SITE_LD = {"@context": "https://schema.org", "@type": "WebSite", "name": "One Thing",
    "alternateName": ["One Thing Dubstep", "broitsonething"], "url": DOMAIN + "/"}

ARTIST_LD = {
    "@context": "https://schema.org", "@type": "MusicGroup", "name": "One Thing",
    "url": DOMAIN + "/", "image": DOMAIN + "/images/one-thing-jacket.jpg", "logo": DOMAIN + "/images/one-thing-logo.png", "genre": ["Dubstep", "Riddim", "Tearout"],
    "foundingLocation": {"@type": "Place", "name": "Cincinnati, Ohio"},
    "member": {"@type": "Person", "name": "Shawn Matthew Silvers"},
    "email": EMAIL, "sameAs": [SPOTIFY, SC, YT, IG, TT, FB],
}


# ---------- fan signup (Brevo form "One Thing Signup" -> list One Thing Fans) ----------
BREVO_ACTION = "https://f2f508e6.sibforms.com/serve/MUIFANv1voK3oKm544PX34np6E9DbMDRlHha1EOp1J8QGLqpGGyS2flozYeR8FtimpF4zJX8GLRL4qspiaygu7IllTeLRyvGUOyx1f0JdoANl2y3PPLJJkVeiZhT7j4RgnatnrEEU75U_sDqsHCZO89OnV3zouPVFM_-VOC9HyP_vozSZonn-pJdyfxE7bGKuml84ui344R84f1v8w=="
JOIN_HEAD = """<link rel="stylesheet" href="https://sibforms.com/forms/end-form/build/sib-styles.css">
<style>:where(.sib-form-message-panel){display:none}</style>
"""
JOIN_SCRIPTS = """<script>
window.REQUIRED_CODE_ERROR_MESSAGE='Please choose a country code';window.LOCALE='en';
window.EMAIL_INVALID_MESSAGE=window.SMS_INVALID_MESSAGE=window.GENERIC_INVALID_MESSAGE=window.INVALID_NUMBER="That doesn't look right. Double-check your email or phone number.";
window.REQUIRED_ERROR_MESSAGE="Drop your email here first.";window.INVALID_DATE="Please enter a valid date";window.REQUIRED_MULTISELECT_MESSAGE='Please select at least 1 option';
window.translation={common:{selectedList:'{quantity} list selected',selectedLists:'{quantity} lists selected',selectedOption:'{quantity} selected',selectedOptions:'{quantity} selected'}};
var AUTOHIDE=Boolean(0);
</script>
<script defer src="https://sibforms.com/forms/end-form/build/main.js"></script>
"""
FREE_DL = "https://www.dropbox.com/scl/fi/jbn2cpkjxfrpftl4s1cgd/One-Thing-SonReal-Fondue-Remix.zip?rlkey=vtqmsk6l2b6ejnz86bmtbt06z&dl=0"  # swap for the free-pack Dropbox folder link
def join_block(big=False, pitch=None, success=None):
    return f"""<section class="ot-join{' ot-join--big' if big else ''}" id="join">
  <div class="wrap ot-join__grid">
    <div class="ot-join__pitch">
      {pitch or """<div class="label">Fan list</div>
      <h2>Get Fondue <span class="acid-t">free</span></h2>
      <p>Join the fan list and get my SonReal Fondue remix as a free WAV + MP3 download, the one y'all keep asking for. Plus new music, merch drops and shows first.</p>"""}
      <div class="ot-join__social"><span>Follow along</span>
        <a class="ot-soc ot-soc--spot" {x(SPOTIFY)}>Spotify</a><a class="ot-soc" {x(TT)}>TikTok</a><a class="ot-soc" {x(IG)}>Instagram</a><a class="ot-soc" {x(YT)}>YouTube</a>
      </div>
    </div>
    <div class="sib-form ot-join__form">
      <div id="sib-form-container" class="sib-form-container">
        <div id="error-message" class="sib-form-message-panel"><div class="sib-form-message-panel__text sib-form-message-panel__text--center"><svg viewBox="0 0 512 512" class="sib-icon sib-notification__icon"><path d="M256 8C119 8 8 119 8 256s111 248 248 248 248-111 248-248S393 8 256 8z"/></svg><span class="sib-form-message-panel__inner-text">Something glitched. Try again in a sec.</span></div></div>
        <div id="success-message" class="sib-form-message-panel"><div class="sib-form-message-panel__text sib-form-message-panel__text--center"><svg viewBox="0 0 512 512" class="sib-icon sib-notification__icon"><path d="M256 8C119 8 8 119 8 256s111 248 248 248 248-111 248-248S393 8 256 8z"/></svg><span class="sib-form-message-panel__inner-text">{success or "You're in. Check your inbox for the Fondue remix."}</span></div></div>
        <div id="sib-container" class="sib-container--large sib-container--vertical">
          <form id="sib-form" method="POST" action="{BREVO_ACTION}" data-type="subscription">
            <div class="sib-input sib-form-block"><div class="form__entry entry_block"><div class="form__label-row">
              <label class="entry__label" for="EMAIL" data-required="*">Email</label>
              <div class="entry__field"><input class="input" type="email" id="EMAIL" name="EMAIL" autocomplete="email" placeholder="you@email.com" data-required="true" required></div>
            </div><label class="entry__error entry__error--primary"></label></div></div>
            <div class="sib-sms-field sib-form-block"><div class="form__entry entry_block"><div class="form__label-row">
              <label class="entry__label" for="SMS">Phone · optional, for drop alerts</label>
              <div class="sib-sms-input-wrapper"><div class="sib-sms-input" data-placeholder="Phone number" data-country-code="US" data-value="" data-attributename="SMS">
                <div class="entry__field"><select class="input" name="SMS__COUNTRY_CODE"><option value="+1" selected>+1 US</option><option value="+1">+1 CA</option><option value="+52">+52 MX</option><option value="+44">+44 GB</option><option value="+353">+353 IE</option><option value="+61">+61 AU</option><option value="+64">+64 NZ</option><option value="+49">+49 DE</option><option value="+31">+31 NL</option><option value="+33">+33 FR</option><option value="+34">+34 ES</option><option value="+39">+39 IT</option><option value="+46">+46 SE</option><option value="+47">+47 NO</option><option value="+45">+45 DK</option><option value="+55">+55 BR</option><option value="+63">+63 PH</option><option value="+91">+91 IN</option><option value="+81">+81 JP</option><option value="+27">+27 ZA</option></select></div>
                <div class="entry__field" style="width:100%"><input type="tel" class="input" id="SMS" name="SMS" autocomplete="tel-national" placeholder="Phone number"></div>
              </div></div>
            </div><label class="entry__error entry__error--primary"></label><label class="entry__error entry__error--secondary"></label>
              <label class="entry__specification ot-consent">By entering your number, you agree to get text alerts from One Thing about new music and drops. Msg &amp; data rates may apply. Msg frequency varies. Reply STOP to opt out.</label>
            </div></div>
            <div class="sib-form-block"><button class="sib-form-block__button sib-form-block__button-with-loader btn acid" form="sib-form" type="submit"><svg class="icon clickable__icon progress-indicator__icon sib-hide-loader-icon" viewBox="0 0 512 512"><path d="M460.116 373.846l-20.823-12.022c-5.541-3.199-7.54-10.159-4.663-15.874 30.137-59.886 28.343-131.652-5.386-189.946-33.641-58.394-94.896-95.833-161.827-99.676C261.028 55.961 256 50.751 256 44.352V20.309c0-6.904 5.808-12.337 12.703-11.982 83.556 4.306 160.163 50.864 202.11 123.677 42.063 72.696 44.079 162.316 6.031 236.832-3.14 6.148-10.75 8.461-16.728 5.01z"/></svg>I'm in</button></div>
            <input type="text" name="email_address_check" value="" class="input--hidden" tabindex="-1" autocomplete="off" aria-hidden="true">
            <input type="hidden" name="locale" value="en">
          </form>
        </div>
      </div>
    </div>
  </div>
</section>"""

def page(path, title, desc, body, ld=None, extra_head="", noindex=False, join=True):
    url = DOMAIN + path
    nav = "\n".join(f'<li><a href="{h}"{" class=\"active\" aria-current=\"page\"" if h == path else ""}>{t}</a></li>' for h, t in NAV)
    lds = "".join(f'<script type="application/ld+json">{json.dumps(d)}</script>\n' for d in (ld or []))
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<!-- Google tag (Tag Manager container for One Thing) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-M35S6GSV"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="website">
<meta property="og:site_name" content="One Thing">
<meta name="application-name" content="One Thing">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}{IMG['share']}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico?v=3" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/images/icon-96.png?v=3">
<link rel="icon" type="image/png" sizes="192x192" href="/images/icon-192.png?v=3">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png?v=3">
<meta name="theme-color" content="#08080b">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;800;900&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={ASSET_V}">
{JOIN_HEAD}{lds}{extra_head}</head>
<body>
<nav>
  <div class="wrap">
    <a href="/" class="logo"><img src="{IMG['logo']}" alt="One Thing home"></a>
    <ul id="menu">
{nav}
    </ul>
    <a href="{BOOK_MAIL}" class="btn acid book">Book One Thing</a>
    <button class="menu-btn" aria-expanded="false" aria-controls="menu">Menu</button>
  </div>
</nav>
<main>
{body}
</main>
{join_block() if join else ''}
<footer>
  <div class="wrap">
    <div>
      <div class="socials">
        <a {x(SPOTIFY)}>Spotify</a><a {x(SC)}>SoundCloud</a><a {x(YT)}>YouTube</a>
        <a {x(IG)}>Instagram</a><a {x(TT)}>TikTok</a><a {x(FB)}>Facebook</a>
      </div>
      <p class="foot-contact"><a href="/join/">Join the fan list</a> · Booking &amp; management: <a href="{BOOK_MAIL}">{EMAIL}</a> · <a href="{PHONE_TEL}">{PHONE}</a></p>
    </div>
    <img src="{IMG['logo']}" alt="" style="height:40px;width:auto">
    <small>© 2026 One Thing · 20k Leagues Records</small>
  </div>
</footer>
<script src="/assets/site.js?v={ASSET_V}"></script>
{JOIN_SCRIPTS}</body>
</html>
"""
    f = OUT / path.lstrip("/") / "index.html" if path.endswith("/") else OUT / path.lstrip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html)

def card(href, img, alt, meta, title, text="", go="Listen", external=True):
    art = f'<img src="{img}" alt="{alt}" loading="lazy">' if img else f'<div class="gen-art">{alt}</div>'
    link = x(href) if external else f'href="{href}"'
    p = f"<p>{text}</p>" if text else ""
    return f'''<a class="card" {link}>
        <div class="art">{art}</div>
        <div class="info"><span class="meta">{meta}</span><h3>{title}</h3>{p}<span class="go">{go}</span></div>
      </a>'''

RELEASES = [
    card(GHOST_PRESAVE, "/images/cover-ghostify.jpg", "Ghostify cover art", "Single · Dec 18", "Ghostify", "New One Thing single. Pre-save it on Spotify now."),
    card(SC + "/rockthatbody", "/images/cover-rock-that-body.jpg", "Rock That Body (One Thing Remix) cover art", "Remix · Out now", "Rock That Body<br>(One Thing Remix)", "Black Eyed Peas, flipped into dubstep at 145. Free on SoundCloud."),
    card(SC + "/cliche", "/images/cover-cliche.jpg", "Cliche (One Thing Remix) cover art", "Remix · Out now", "Cliche<br>(One Thing Remix)", "Borgeous original, flipped into dubstep. Free on SoundCloud."),
    card(IDFK, IMG["idfk"], "IDFK cover art", "Single · Out now", "IDFK", "Spotify, Beatport and all platforms."),
    card(GUMMY, IMG["gummy"], "Gummy (One Thing Remix) cover art", "Remix · Out now", "Gummy<br>(One Thing Remix)", "Digifits original, remixed by One Thing."),
    card(SC + "/01-everything-loaded", IMG["everything"], "Everything Loaded dubstep edit cover art", "Dubstep edit · SoundCloud", "Everything Loaded", "Free on SoundCloud."),
]
MIXES = [
    card(SC + "/one-thing-riddim-part-2-dj-mix", "/images/cover-riddim-part-2.jpg", "Riddim Part 2 DJ mix cover art", "34 min · New mix", "Riddim Part 2", go="Play"),
    card(SC + "/riddim-part-1", "/images/cover-riddim-part-1.jpg", "Riddim Part 1 DJ mix cover art", "32 min · DJ mix", "Riddim Part 1", go="Play"),
    card(SC + "/october-2026-riddim-dj-mix", IMG["mix_oct"], "October 2026 Riddim DJ Mix cover", "20 min · Oct 2026", "October Riddim Mix", go="Play"),
    card(SC + "/wubsandwich", IMG["mix_wub"], "Wub Sandwich Mix cover", "34 min", "Wub Sandwich", go="Play"),
    card(SC + "/swampy-wubs-mix", IMG["mix_swamp"], "Swampy Wubs Mix cover", "59 min", "Swampy Wubs", go="Play"),
]

COUNTDOWN = f'''<div class="count" data-drop="{GHOST_ISO}" aria-live="polite">
        <div><b data-k="d">--</b><span>Days</span></div>
        <div><b data-k="h">--</b><span>Hours</span></div>
        <div><b data-k="m">--</b><span>Min</span></div>
        <div><b data-k="s">--</b><span>Sec</span></div>
      </div>'''

SOON = f'''<section class="soon" id="next">
  <div class="wrap soon-grid">
    <img src="/images/cover-ghostify.jpg" alt="One Thing – Ghostify single cover art">
    <div>
      <div class="label">Next drop</div>
      <h2>Ghostify</h2>
      <div class="date">Friday, December 18 · 12AM</div>
      {COUNTDOWN}
      <div class="btns"><a class="btn hot" {x(GHOST_PRESAVE)} data-drop-cta="{GHOST_PRESAVE}">Pre-save on Spotify</a></div>
    </div>
  </div>
</section>'''

PLAYLIST = f'''<section id="playlist">
  <div class="wrap album-grid">
    <div>
      <div class="label">Playlist · For DJs</div>
      <h2>Riddim for DJs</h2>
      <p class="copy">Heavy riddim picked by One Thing for building your next set. Follow it on Spotify, or grab the tracks on SoundCloud.</p>
      <div class="btns">
        <a class="btn acid" {x(RIDDIM_SPOTIFY)}>Follow on Spotify</a>
        <a class="btn" {x(RIDDIM_SC)}>Listen on SoundCloud</a>
      </div>
    </div>
    <a {x(RIDDIM_SPOTIFY)}><img src="{IMG['riddim']}" alt="Riddim for DJs playlist cover" loading="lazy"></a>
  </div>
</section>'''

BOOKING = f'''<section class="booking drip" id="book">
  <div class="wrap">
    <div class="label" style="justify-content:center">Booking &amp; management</div>
    <h2>Book One Thing</h2>
    <p>Clubs, festivals, private events and collabs. Grab the press kit for bio, photos and music.</p>
    <div class="btns">
      <a class="btn acid" href="{BOOK_MAIL}">Email for booking</a>
      <a class="btn" href="/presskit/">View press kit</a>
    </div>
    <div class="contact"><a href="{BOOK_MAIL}">{EMAIL}</a><a href="{PHONE_TEL}">{PHONE}</a></div>
  </div>
</section>'''

def reacts(sid, title, cover, url, quotes):
    items = "".join(f'<li><q>{q}</q><cite>{c}</cite></li>' for q, c in quotes)
    return f'''<section id="{sid}">
  <div class="wrap">
    <div class="label">What they're saying about {title}</div>
    <div class="reacts" style="margin-top:28px">
      <a href="{url}" target="_blank" rel="noopener"><img class="cov" src="{cover}" alt="{title} cover art" loading="lazy"></a>
      <ul>{items}</ul>
    </div>
  </div>
</section>'''

REACTS = reacts("idfk-press", "IDFK", "/images/cover-idfk.jpg", "https://open.spotify.com/track/3NnJxuHOIrjuUmQeSTVJSX", [
    ("Sick bass groove", "Electronic Festival"), ("Fresh and heavy-hitting sound", "EKM.co"),
    ("Gritty, sharp sound design", "Duke Gray"), ("The quality is on point", "EmkayMusic"),
    ("The production feels really cool", "T-Verse"), ("I really like the vibe", "Kumori City")])

SMF_REACTS = reacts("surprise-mf-press", "Surprise MF", "/images/cover-surprise-mf.jpg", "https://distrokid.com/hyperfollow/onething1/surprise-mf", [
    ("Truly super sweet stuff", "Ingrown Radio"), ("The switch up is sick", "King Step"),
    ("The drop was pretty sick", "Team Blackout Official"), ("Sick bass groove", "Electronic Festival"),
    ("Really cool track", "MindGum"), ("Great track", "Oyogi Records"), ("Cool and cosy vibe", "Duke Gray")])

QUOTES = '''<div class="quotes">
    <div class="quote"><q>Hits like a Red Bull-fueled freight train.</q><cite>— Melodrift</cite></div>
    <div class="quote"><q>Hits like a sucker punch in a mosh pit.</q><cite>— Entertainment Now</cite></div>
  </div>'''

# ---------------------------------------------------------------- HOME
page("/", "One Thing | Dubstep Producer & DJ – Cincinnati",
     "One Thing is a dubstep & riddim producer and DJ from Cincinnati. New single Surprise MF out Dec 4. Hypnosis hit #3 on Beatport. Music, merch and booking.",
     f'''<header class="hero" id="top">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <h1 class="logo-h1"><img src="{IMG['logo']}" alt="One Thing"></h1>
        <p class="tag"><b>Dubstep producer &amp; DJ</b> <span style="white-space:nowrap">· Cincinnati, OH</span></p>
        <div class="btns">
          <a class="btn acid" {x(SPOTIFY)}>Follow on Spotify</a>
          <a class="btn" {x(SC)}>SoundCloud</a>
        </div>
        <p class="new">New mix <a {x(SC + "/one-thing-riddim-part-2-dj-mix")}>Riddim Part 2 – 34 min, out now</a></p>
        <p class="new" data-until="{GHOST_ISO}">New single <a {x(GHOST_PRESAVE)}>Ghostify – pre-save, out Dec 18</a></p>
        <template data-after="{GHOST_ISO}"><p class="new">New single <a {x(GHOST_PRESAVE)}>Ghostify – out now</a></p></template>
      </div>
      <div class="hero-video">
        <span class="badge">Live</span>
        <video autoplay muted loop playsinline preload="auto" poster="/images/hero-poster.jpg" aria-label="One Thing DJing to a packed crowd">
          <source src="/video/one-thing-live.mp4" type="video/mp4">
        </video>
      </div>
    </div>
    <div class="wub" aria-hidden="true" id="wub"></div>
  </div>
</header>

{SOON}

{SMF_REACTS}

<section id="music" class="drip">
  <div class="wrap">
    <div class="head">
      <div><div class="label">Releases</div><h2>Latest music</h2></div>
      <a class="btn" href="/music/">All music</a>
    </div>
    <div class="grid">
      {"".join(RELEASES[:3])}
    </div>
  </div>
</section>

{REACTS}

<section id="hypnosis">
  <div class="wrap album-grid">
    <a {x(HYP_SPOTIFY)}><img src="{IMG['hypnosis']}" alt="One Thing – Hypnosis album cover" loading="lazy"></a>
    <div>
      <div class="label">The album</div>
      <h2>Hypnosis</h2>
      <div class="rank"><b>#3</b><span>Dubstep album<br>on Beatport</span></div>
      <p class="copy">The debut full-length from One Thing. Streaming everywhere, and on vinyl.</p>
      <div class="btns">
        <a class="btn acid" {x(HYP_SPOTIFY)}>Listen on Spotify</a>
        <a class="btn" href="/merch/#digital">Buy the download</a>
        <a class="btn" {x(HYP_VINYL)}>Order vinyl</a>
      </div>
    </div>
  </div>
</section>

<section id="mixes" class="drip">
  <div class="wrap">
    <div class="head">
      <div><div class="label">DJ mixes</div><h2>Mixes</h2></div>
      <a class="btn" {x(SC)}>Follow on SoundCloud</a>
    </div>
    <div class="grid four">
      {"".join(MIXES[:4])}
    </div>
  </div>
</section>

{PLAYLIST}

<section id="shop" class="drip">
  <div class="wrap merch-feature">
    <div>
      <div class="label">Merch</div>
      <h2>Rep the wub</h2>
      <p class="copy" style="color:var(--muted);margin-top:16px;max-width:44ch">Hoodies and tees with the logo up front and the hand on the back, trucker hats, beanies, the Surprise MF poster, stickers, music downloads and vinyl. The store is open.</p>
      <div class="btns"><a class="btn acid" href="/merch/">Shop now</a></div>
    </div>
    <div class="pair">
      <a class="product" href="/merch/"><div class="shot"><img src="{IMG['hoodie']}" alt="One Thing hoodie, back" loading="lazy"></div></a>
      <a class="product" href="/merch/"><div class="shot"><img src="{IMG['tee_red']}" alt="One Thing tee, front" loading="lazy"></div></a>
    </div>
  </div>
</section>

{BOOKING}

<section style="padding:64px 0">
  <div class="wrap">
    <h2 style="font-size:clamp(22px,3vw,30px)">One Thing – Dubstep Producer &amp; DJ from Cincinnati, Ohio</h2>
    <p class="note" style="max-width:80ch">One Thing is a dubstep producer and DJ based in Cincinnati, Ohio, making dubstep, riddim and tearout. His debut album <i>Hypnosis</i> reached #3 on Beatport's dubstep album chart and is available on all streaming platforms and on vinyl. His newest releases are the single <i>IDFK</i> and <i>Gummy (One Thing Remix)</i>, with <i>Surprise MF</i> dropping Friday, December 4. Releases are on 20k Leagues Records.</p>
  </div>
</section>''', ld=[SITE_LD, ARTIST_LD])

ALBUM_LD = {
    "@context": "https://schema.org", "@type": "MusicAlbum", "name": "Hypnosis",
    "byArtist": {"@type": "MusicGroup", "name": "One Thing", "url": DOMAIN + "/"},
    "datePublished": "2026-09-04", "genre": "Dubstep", "image": DOMAIN + IMG["hypnosis"],
    "url": DOMAIN + "/music/", "recordLabel": "20k Leagues Records",
    "sameAs": [HYP_SPOTIFY, HYP_APPLE, HYP_SC, HYP_BEATPORT],
}

# ---------------------------------------------------------------- MUSIC
page("/music/", "Music | One Thing – Dubstep Producer & DJ",
     "Stream every One Thing release: IDFK, Gummy (One Thing Remix), the Hypnosis album, Fondue remix and DJ mixes. Dubstep, riddim and tearout from Cincinnati.",
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="label">Music</div>
    <h1>All <span>the wubs</span></h1>
    <p class="sub">Singles, remixes, the debut album and DJ mixes from One Thing. Dubstep, riddim and tearout out of Cincinnati.</p>
    <div class="btns">
      <a class="btn acid" {x(SPOTIFY)}>Follow on Spotify</a>
      <a class="btn" {x(SC)}>Follow on SoundCloud</a>
    </div>
  </div>
</section>

{SOON}

<section>
  <div class="wrap">
    <div class="head"><div><div class="label">Out now</div><h2>Releases</h2></div></div>
    <div class="grid">
      {"".join(RELEASES)}
      {card(HYP_SPOTIFY, IMG["hypnosis"], "Hypnosis album cover", "Album · #3 Beatport Dubstep", "Hypnosis", "The debut album. Streaming, download and vinyl.")}
      {card(SC + "/one-thing-fondue-remix", "/images/cover-fondue.jpg", "Fondue (One Thing Remix) cover art", "Remix · Fan favorite", "Fondue (One Thing Remix)", "The SonReal remix y'all keep asking for.")}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head"><div><div class="label">Spotify</div><h2>Top tracks</h2></div></div>
    <div class="embed-box">
      <iframe height="452" loading="lazy" title="One Thing on Spotify" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" src="https://open.spotify.com/embed/artist/4Ao6fECZ6oGkJ9uabXRJIV?theme=0"></iframe>
    </div>
  </div>
</section>

{PLAYLIST}

<section style="padding-top:0;border-top:none">
  <div class="wrap">
    <div class="embed-box">
      <iframe height="452" loading="lazy" title="Riddim for DJs playlist on Spotify" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" src="https://open.spotify.com/embed/playlist/7IgwXTfnMsNa9rrYEqkp5e?theme=0"></iframe>
    </div>
  </div>
</section>

<section id="mixes">
  <div class="wrap">
    <div class="head">
      <div><div class="label">DJ mixes</div><h2>Mixes</h2></div>
      <a class="btn" {x(SC)}>All mixes on SoundCloud</a>
    </div>
    <div class="grid four">
      {"".join(MIXES[:4])}
    </div>
  </div>
</section>

{BOOKING}''', ld=[ARTIST_LD, ALBUM_LD])

# ---------------------------------------------------------------- HYPNOSIS
# old /hypnosis/ URL -> Music page
_h = OUT / "hypnosis/index.html"
_h.parent.mkdir(parents=True, exist_ok=True)
_h.write_text('<!DOCTYPE html><html><head><meta charset="UTF-8"><meta http-equiv="refresh" content="0; url=/music/">'
              '<link rel="canonical" href="https://www.broitsonething.com/music/"><meta name="robots" content="noindex">'
              '<title>Hypnosis moved</title></head><body><a href="/music/">Hypnosis is on the Music page.</a></body></html>')

# ---------------------------------------------------------------- VIDEO
page("/video/", "Video | One Thing – Riddim & Dubstep DJ Sets",
     "Watch One Thing: the 34-minute Riddim Part 2 mix, a 30-minute live DJ set, official visualizers for Gummy and Fondue (One Thing Remix), crowd clips and new drops. Dubstep, riddim and tearout from Cincinnati, Ohio.",
     f'''<section class="vhero">
  <div class="wrap">
    <div class="label">Video</div>
    <h1>Watch <span>the wub</span></h1>
    <p class="sub">DJ sets, studio sessions and drops from One Thing, the dubstep, riddim and tearout producer out of Cincinnati.</p>
    <div class="feature">
      {yt(f"https://www.youtube.com/embed/{RP2_MIX}?rel=0", "One Thing - Riddim Part 2 (34 minute riddim mix)")}
      <div class="feature-cap">
        <div><span>New mix · 34 minutes · 33 tracks</span><b>One Thing – Riddim Part 2</b></div>
        <a class="btn acid" {x(SC + "/one-thing-riddim-part-2-dj-mix")}>Listen on SoundCloud</a>
      </div>
    </div>
  </div>
</section>

<section style="padding:64px 0"><div class="wrap">{QUOTES}</div></section>

<section id="visualizers">
  <div class="wrap">
    <div class="head">
      <div><div class="label">Official visualizers</div><h2>Watch the drops</h2></div>
      <a class="btn" {x(YT + "?sub_confirmation=1")}>Subscribe</a>
    </div>
    <div class="viz-grid">
      <div class="feature">
        {yt(f"https://www.youtube.com/embed/{GHOST_VIZ}?rel=0", "One Thing - Ghostify official visualizer")}
        <div class="feature-cap">
          <div><span data-until="{GHOST_ISO}">Visualizer · Premieres Dec 18, 12AM</span><template data-after="{GHOST_ISO}"><span>Visualizer · New single</span></template><b>One Thing – Ghostify</b></div>
          <a class="btn acid" {x(GHOST_PRESAVE)}>Pre-save</a>
        </div>
      </div>
      <template data-after="{DROP_ISO}">
      <div class="feature">
        {yt(f"https://www.youtube.com/embed/{SMF_VIZ}?rel=0", "One Thing - Surprise MF official visualizer")}
        <div class="feature-cap">
          <div><span>Visualizer · New release</span><b>One Thing – Surprise MF</b></div>
          <a class="btn acid" {x(SMF_SPOTIFY)}>Listen</a>
        </div>
      </div>
      </template>
      <div class="feature">
        {yt(f"https://www.youtube.com/embed/{RTB_VIZ}?rel=0", "Black Eyed Peas - Rock That Body (One Thing Remix) official visualizer")}
        <div class="feature-cap">
          <div><span>Visualizer · New remix</span><b>Black Eyed Peas – Rock That Body (One Thing Remix)</b></div>
          <a class="btn acid" {x(SC + "/rockthatbody")}>SoundCloud</a>
        </div>
      </div>
      <div class="feature">
        {yt(f"https://www.youtube.com/embed/{CLICHE_VIZ}?rel=0", "Borgeous - Cliche (One Thing Remix) official visualizer")}
        <div class="feature-cap">
          <div><span>Visualizer · Remix</span><b>Borgeous – Cliche (One Thing Remix)</b></div>
          <a class="btn acid" {x(SC + "/cliche")}>SoundCloud</a>
        </div>
      </div>
      <div class="feature">
        {yt(f"https://www.youtube.com/embed/{GUMMY_VIZ}?rel=0", "Digifits - Gummy (One Thing Remix) official visualizer")}
        <div class="feature-cap">
          <div><span>Visualizer · Riddim</span><b>Digifits – Gummy (One Thing Remix)</b></div>
          <a class="btn acid" {x(GUMMY)}>Spotify</a>
        </div>
      </div>
      <div class="feature">
        {yt(f"https://www.youtube.com/embed/{DEMO_VIDEO}?rel=0", "One Thing 30-minute DJ set")}
        <div class="feature-cap">
          <div><span>DJ set · 30 minutes</span><b>One Thing Live DJ Set</b></div>
          <a class="btn acid" {x(YT + "?sub_confirmation=1")}>Subscribe</a>
        </div>
      </div>
      <div class="feature">
        {yt(f"https://www.youtube.com/embed/{FONDUE_VIZ}?rel=0", "SonReal - Fondue (One Thing Remix) official visualizer")}
        <div class="feature-cap">
          <div><span>Visualizer · Fan favorite</span><b>SonReal – Fondue (One Thing Remix)</b></div>
          <a class="btn acid" {x(FONDUE_SC)}>SoundCloud</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <div><div class="label">YouTube</div><h2>All videos</h2></div>
      <a class="btn" {x(YT + "/videos")}>Open channel</a>
    </div>
    <div class="feature" style="border-color:var(--line);box-shadow:none">
      {yt(f"https://www.youtube.com/embed/videoseries?list={UPLOADS_PLAYLIST}&rel=0", "One Thing – all YouTube uploads")}
      <div class="feature-cap"><div><span>Playlist</span><b>Use the playlist icon in the player to browse every upload</b></div></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head"><div><div class="label">Short-form</div><h2>TikTok &amp; Reels</h2></div></div>
    <div class="social-grid">
      <div class="tt">
        <div class="tt-player"><iframe src="https://www.tiktok.com/player/v1/{TT_PINNED}?music_info=1&amp;description=1&amp;rel=0" title="One Thing on TikTok" loading="lazy" allow="fullscreen; encrypted-media" allowfullscreen></iframe></div>
      </div>
      <div class="side">
        <div class="block">
          <div class="label">On TikTok</div>
          <h3>Fondue remix</h3>
          <p>New drops, studio clips and previews of tracks like the "Fondue" remix land on TikTok first.</p>
          <div class="btns">
            <a class="btn acid" {x(TT)}>Follow on TikTok</a>
            <a class="btn" {x(SC + "/one-thing-fondue-remix")}>Hear Fondue</a>
          </div>
        </div>
        <div class="block">
          <div class="label">Instagram</div>
          <h3>@broitsonething</h3>
          <p>Reels, behind-the-scenes and release news.</p>
          <div class="btns"><a class="btn" {x(IG)}>Follow on Instagram</a></div>
        </div>
      </div>
    </div>
  </div>
</section>

{BOOKING}''')

# ---------------------------------------------------------------- PRESS KIT
page("/presskit/", "Press Kit (EPK) | One Thing – Dubstep Producer & DJ",
     "Electronic press kit for One Thing, Cincinnati dubstep producer and DJ. Bio, fast facts, music, video, press photos, logos and booking contact.",
     f'''<section class="epk-hero">
  <div class="wrap epk-grid">
    <div>
      <div class="label">Electronic press kit</div>
      <h1 class="logo-h1"><img src="{IMG['logo']}" alt="One Thing"></h1>
      <p class="kicker">Dubstep · Riddim · Tearout<br><em>Cincinnati, Ohio</em></p>
      <div class="btns">
        <a class="btn acid" href="{BOOK_MAIL}">Book One Thing</a>
        <a class="btn" href="{PHOTO_ZIP}" download>Press photos (.zip)</a>
        <a class="btn" href="{LOGO_ZIP}" download>Logos (.zip)</a>
      </div>
    </div>
    <div class="portrait"><img src="{IMG['jacket']}" alt="One Thing, dubstep producer and DJ from Cincinnati"></div>
  </div>
</section>

<section style="padding-top:0;border-top:none">
  <div class="wrap">
    <div class="facts">
      <div class="fact"><span>Debut album</span><b>Hypnosis</b><small>#3 · Beatport Dubstep Albums chart</small></div>
      <div class="fact"><span>Fan favorite</span><b>Fondue</b><small>SonReal remix fans keep asking for</small></div>
      <div class="fact"><span>Out now</span><b>IDFK &amp; Gummy</b><small>Gummy (One Thing Remix) · Digifits original</small></div>
      <div class="fact"><span>Next drop</span><b>Surprise MF</b><small>Friday, December 4</small></div>
    </div>
  </div>
</section>

<section style="padding:64px 0"><div class="wrap">{QUOTES}</div></section>

{SMF_REACTS}

{REACTS}

<section>
  <div class="wrap bio-grid">
    <div class="bio">
      <div class="label">Bio</div>
      <h2>Always comes back to the wub</h2>
      <p>One Thing is the dubstep alter ego of Cincinnati producer and multi-instrumentalist Shawn Matthew Silvers.</p>
      <p>The project refuses to sit still. It hops genres without warning, but it always lands back on dubstep. One Thing started releasing music in 2026 with the Jersey club tracks "Drill Type" and "If You Get List (VIP)" and the drum &amp; bass cut "Heartbreaker."</p>
      <p>His debut album, <i>Hypnosis</i>, came out September 4 and climbed to #3 on Beatport's Dubstep Albums chart. His remix of SonReal's "Fondue" became a fan favorite, and he followed with the single <i>IDFK</i> and <i>Gummy (One Thing Remix)</i>. His next single, <i>Surprise MF</i>, lands December 4.</p>
    </div>
    <aside class="quick">
      <div class="label">Fast facts</div>
      <dl>
        <dt>Artist</dt><dd>One Thing</dd>
        <dt>Real name</dt><dd>Shawn Matthew Silvers</dd>
        <dt>Genres</dt><dd>Dubstep, Riddim, Tearout</dd>
        <dt>Based in</dt><dd>Cincinnati, Ohio, USA</dd>
        <dt>Label</dt><dd>20k Leagues Records</dd>
        <dt>Booking</dt><dd><a href="{BOOK_MAIL}">{EMAIL}</a></dd>
        <dt>Phone</dt><dd><a href="{PHONE_TEL}">+1 (513) 400-4720</a></dd>
      </dl>
    </aside>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <div><div class="label">Listen &amp; watch</div><h2>Hear the set</h2></div>
      <a class="btn" {x(SC)}>SoundCloud</a>
    </div>
    <div class="players">
      <div class="player wide">
        <span class="meta">Video · 30-minute demo set</span>
        <h3>One Thing Live DJ Set</h3>
        <p>What a One Thing set looks and sounds like.</p>
        {yt(f"https://www.youtube.com/embed/{DEMO_VIDEO}", "One Thing 30-minute demo DJ set")}
      </div>
      <div class="player"><span class="meta">New DJ mix · 34 minutes</span><h3>Riddim Part 2</h3><p>33 tracks of riddim, no breaks.</p>{sc_player("one-thing-riddim-part-2-dj-mix")}</div>
      <div class="player"><span class="meta">Audio demo</span><h3>Riddim Part 1</h3><p>Riddim demo mix.</p>{sc_player("riddim-part-1")}</div>
      <div class="player"><span class="meta">Fan-favorite remix</span><h3>Fondue (One Thing Remix)</h3><p>The SonReal remix y'all keep asking for.</p>{sc_player("one-thing-fondue-remix")}</div>
      <div class="player wide">
        <span class="meta">Debut album · #3 Beatport Dubstep Albums</span>
        <h3>Hypnosis</h3><p>Stream the full album.</p>
        <iframe height="352" loading="lazy" title="Hypnosis by One Thing on Spotify" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" src="https://open.spotify.com/embed/album/7vM3bdSDQ2LKIc8Do8xraT?theme=0" style="border-radius:12px"></iframe>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <div><div class="label">Press assets</div><h2>Photos &amp; logos</h2></div>
      <a class="btn acid" href="{PHOTO_ZIP}" download>Download all photos</a>
    </div>
    <div class="photos">
      <div class="photo"><img src="{IMG['jacket']}" alt="One Thing press photo – Leather jacket portrait" loading="lazy"><div class="cap">Leather jacket portrait<a href="{IMG['jacket']}" download>Download</a></div></div>
      <div class="photo"><img src="{IMG['bw']}" alt="One Thing press photo – Black &amp; white portrait" loading="lazy"><div class="cap">Black &amp; white portrait<a href="{IMG['bw']}" download>Download</a></div></div>
      <div class="photo"><img src="{IMG['profile']}" alt="One Thing press photo – Profile / avatar" loading="lazy"><div class="cap">Profile / avatar<a href="{IMG['profile']}" download>Download</a></div></div>
      <div class="photo"><img src="{IMG['venice']}" alt="One Thing press photo – Venice" loading="lazy"><div class="cap">Venice<a href="{IMG['venice']}" download>Download</a></div></div>
      <div class="photo"><img src="{IMG['chicago']}" alt="One Thing press photo – Chicago" loading="lazy"><div class="cap">Chicago<a href="{IMG['chicago']}" download>Download</a></div></div>
      <div class="photo logo-tile" style="display:block"><div class="box"><img src="{IMG['logo']}" alt="One Thing full color logo" loading="lazy"></div><div class="cap">Logos (PNG + SVG)<a href="{LOGO_ZIP}" download>Download</a></div></div>
    </div>
  </div>
</section>

{BOOKING}''', ld=[ARTIST_LD])

# ---------------------------------------------------------------- MERCH
PRODUCTS = [  # (front image, back/hover image or None, name, details, product url, price)
    # apparel images are Fourthwall's own product photos, hotlinked from their CDN (update from the store gallery when designs change)
    ("https://imgproxy.fourthwall.dev/ZKt6UJcpbB4Jud2QB9WmBtMQAJB355NCneoetsB2Xpk/w:1920/sm:1/enc/pm-LTlP9SFm33BiO/DZ7937haR1xjiK1y/Ikc8o8768NIjHVe1/-5oeSoSJT4WDGHjc/ektP2Alx8ofnY3St/BLxUZWgBuujMoJdG/S4sSVFXnFmgCYFkJ/IicYSXDy2CPOEp3Q/o7DzN7obLZGGFmJP/qeq06XSRPlzG1_T8/B6aMT0WTL-Ozsuu0/oIKx5ikTagQrtxTC/HTdzoV3XhFj7RyeL/dH4KyaH20WL-j605/XoTyVHcR3tA.jpg", "https://imgproxy.fourthwall.dev/kxqaP7ZsDl0hM9seiZPkVXQi9g4LuErQGxveJWenNLE/w:1920/sm:1/enc/N_dipiQsXJurA_W_/OiQqI1bJ7VhJ-Afc/83FRJvtQVDYt0a_3/6HBENqzce3xw5bk-/F7MPyL2nnS9MeNqT/nx4wq6bumRa-YoRJ/DPJD3bJyllReyozG/MmsdaERhwsv0rJw4/h41fJOI5gePLv71l/kfwL4-u9DwQhD1AC/RFkXLD4tu4np8gTM/N1V2vTX5m9HW20mK/XLsKjIL-EiAIE5wK/OMUSHeJ0cqJy8fIr/q28fqsh0YPg.jpg", "Surprise MF Tee", "Red · Face stencil front, hand on upper back", SP + "surprise-mf-shirt", "$28"),
    ("https://imgproxy.fourthwall.dev/x2esa4LWC6SG32Fr795KughOJ5W-lOX8HPO-86AMNdw/w:1920/sm:1/enc/nwbul2rhTjrQB8Aq/UV3GLqmPWgW9FyCz/dJGjLlCBvE94az3d/TCR1J3cBidi7CojB/0vPyPbtSVsQXJ7KC/g_t-1FYieDJKgG_M/_Ipue3lLErf5VQqg/tKkVaqyMtlxYtbhZ/EjZfE75dCR2HvXF-/XGk8wf-RLtdgjdMo/Z9ElpbCJaTReSS_g/pvqdU9MzYZ8Vg9XP/FoG7_LWXcAFZ4kM5/Gg6SSY-GjVkv51OY/8zZaEK77Eog.jpg", "https://imgproxy.fourthwall.dev/4P3P3Zi4pBncj3vM42gFaq407VjbmadHrOd0z18ZjrE/w:1920/sm:1/enc/lpG0B6qhRzpGvK3V/PXVMa6-ZvEx6ephi/mbfabXNiNNkn5AB3/v2C3KViI2mMC5LnG/QGXj6UxQRaQF-4d3/aC7fV2jYRUzvr3D3/Uto7uUw4xTm-sDRo/BAjxAAt2aoI3cx4y/aqZYuQo7IAOg7DZa/EPq5HgmfIodBvofR/uzatkeRWgkJtQjNl/s9vJU3HtWzRxBiPg/8u8tHNbKd46SjQ0-/3b1alJrd61MPQ3Ht/cHfg7iROzAg.jpg", "One Thing Pop Art Tee", "White · Pop art grid front, logo on upper back", SP + "one-thing-pop-art-white-tee", "$30"),
    ("https://imgproxy.fourthwall.dev/2msmlBgXkLfkGO-lzdVY7KL1D93HhNEKWHcE16rOgM0/w:1920/sm:1/enc/-tOJoAa071kOxmEz/64Gyqts5LVx8Cr_D/Ptuz66xjwZ6FouZ6/5RCDIsx81sZmVtzL/_tL6yo67-08qXQan/yWbS64vgXn9ydWyc/7yivz6mlEDyIaw9n/-X7S9TCnR_o8_BSR/i9D4eSzMNg1JFOHd/-mjXI_blpE0l02uN/Rwi9couCxqdxBoA0/H67eng43nLtrZk39/sRZhcwZL40fmGDpw/3dFpH2RvHjPzE4K5/HWYVZV8w4rk.jpg", "https://imgproxy.fourthwall.dev/G0-g6HYp0O2cpLWW9JCM0izaWmPP6wUPLGw6pmfBX8A/w:1920/sm:1/enc/tYKRcvihyg1O_TXp/CypRKwG3y3FHs-E0/rtsZa_XHnQ7ZvnrV/6WneVHtGoc1MqzaW/0CT8EJg0NKNtsx3X/Y7KEgarpnbTPpXNI/McIkb2wvtYCKKcEE/1curjJJrOar8NbRy/cpyDpexy1jxLlMwI/Bhh_WVhcgrib44pC/sUOpNAdEFHE84vpw/2yxSa7x5Gq6D88SD/YErdVMRVxNK3lBFF/hrM_w57kmdCXSwgu/vq6QCFFzZXg.jpg", "One Thing Hoodie", "Black · Logo front, hand back", SP + "one-thing-black-hoodie", "$45"),
    ("https://imgproxy.fourthwall.dev/aVGDdw-FkLlEcLWZpgZHWp2bcXssVEOv33rYPG-J3rc/w:1920/sm:1/enc/O4Xz71yioq3PCX6h/0oP7aYXY_QhGxFqs/zm45je6gAjC1nJGF/1RzhgSqOv1cvYETI/A_DqCJyfQjLYFuSX/iT2J4qWr_rLRYjDB/zBfmkoDvpOCvD57_/LsnwnlrQCZhaMGRW/7TbtnQrFbwBSv7qL/kRouOnFnck3WtOqP/f6gUkwI90rzDF59Y/4aLgYpTOboPoSwwL/iFD_RvftrzSeBF8w/AmcKum0G5_vWLvO0/QbZMpaNKZWI.jpg", "https://imgproxy.fourthwall.dev/6Kh4s7XJ9-o7gUwTiOWM19n8kBRidniSBgXxxOZZ4Aw/w:1920/sm:1/enc/oBBDO47u-YEI44C_/nCJExxSnG-e-BkvO/S4Er4vGfaMibHQu3/BXu2icvIFXoURyCl/sBKkxSNewaSDRfCg/_IU1ooNSW0JkFxw_/svmEZoErdSNJsJba/ZAhRYWhCoKK4h3fc/2Deg4iCeIofH1-_x/N_4YztknaUkV-EDp/SQIVnfwhNPXEGQcW/iDLoANKPM6wakTgq/3YbjcagLbRODhWqR/HrfDiwa9gj5tqzyp/QMPo4sEoxMM.jpg", "One Thing Tee", "Black · Logo front, hand back", SP + "one-thing-black-tee", "$30"),
    ("https://imgproxy.fourthwall.dev/hDtqfZyaxO-GafZ1zh9JNlCO9L6p4537sdPS9Uunays/w:1920/sm:1/enc/wAVc3HRXQK6HFhb6/BfwzrvLx_mJsgie2/8Khia_fkI6WFVoHH/ELW0aH6HUKSXPEpO/L2nRRCfmE1MQNxNk/Aew8aFmxBrOXEaH-/IlWGv-xBJuWsU7en/qiClFjBoBRRVj0vr/k7zAie7goWLLEhY0/4tGscUO7jae_jsu2/kfextHpn_47SIZuq/8YrW1noovLL8yEHa/CKrOxLP2qQDLDUxD/2FL-h_G7LUNvpe9W/ohvHQxc2ZSU.jpg", "https://imgproxy.fourthwall.dev/75ks8GrDT8x4CSbE2S8I3rzCFRHWLsFoLDdjxT8qmW0/w:1920/sm:1/enc/ZukTqp1JqFlZa7we/Lz25aEv0C3IEGWTc/Y5sucY9u7A1t7LP7/Oz7UmEX_zoBSKHHR/RC4Upto_CID5VchO/gdSyE-uWjLTcZR6O/VVOj7vyYsDN78Cq0/IBAKc7NYebcpCbSx/Enprvv71ed-mBxiy/ahwAOgk-78XnHQRW/byDqf8pb7e96KeYg/v0ILKNS3_UF02XmJ/cvfhXH-V4uvSwfP-/GpcCajOPNMtQu1lN/WDNybKPhqxQ.jpg", "One Thing Trucker Hat", "Black / grey mesh · Embroidered logo", SP + "one-thing-trucker-hat", "$32"),
    ("https://imgproxy.fourthwall.dev/nB-XtWxNKf1JqpTOwiOXHmntjlPVDxyA01FZN44Fxu8/w:1920/sm:1/enc/ljNHy2SNZvcm6Jaj/c7ZI9uIrNmxvAheP/Jo4i-emVXUTb1sOl/ba4nzZn2VNuR3kr5/L7quS7IKKaGGKRV-/X3Aap33VekRYXXEp/nkIqFXxZ-YH_KBot/Jl8_joydFeNce_BT/YjwB5NQt-4jHk3mP/CffXBKSuDc2H_wty/yNh7GOc-ajLWIVx0/iLv6FXxZYyIdIHUz/nGn1qdIlZu3CVcJO/zodHo2_Rt5OrcyNS/NBiwAPoGoCo.jpg", "https://imgproxy.fourthwall.dev/-hJrhYgjqcQml2Y1t6oM2mKoLq-ZMjACGyysc62dnvY/w:1920/sm:1/enc/N9miGjfPoGlhscxh/7Hf8y7AiDjEQj3nE/bByxBpelkkvhlToz/WzUq5hfv0X294ZzP/2HUUtcRSgGABG2kJ/20wuq9JYIXTu4mDm/4tInt7lVHkrdNqI1/UuYq4Dlo1N1OYyyx/l5OUTkxAAOG96rtj/G2FsvVAyOutMZqM4/bDvgocxtIlhUOS38/EPJbim8IDl9-V6hG/SjwoD90Ul6yzFmNx/4B87JkOYy0MshVnb/rxYP0UfCnoA.jpg", "One Thing Beanie", "Black cuffed knit · Embroidered logo", SP + "one-thing-beanie", "$26"),
    ("/images/merch/poster-surprise-mf.webp", None, "Surprise MF Poster", "Art print · Matte paper", SP + "surprise-mf-poster", "$15"),
    ("/images/merch/sticker-logo.webp", None, "One Thing Logo Sticker", "Kiss-cut · Vinyl", SP + "one-thing-kiss-cut-sticker", "$5"),
]
DIGITAL = [
    ("/images/cover-hypnosis.jpg", None, "Hypnosis – Full Album", "Download · WAV", SP + "hypnosis-album-digital-download-wav", "$10"),
    ("/images/cover-idfk.jpg", None, "IDFK", "Download · WAV + MP3", SP + "idfk-digital-download-wav-mp3", "$2"),
    ("/images/cover-surprise-mf.jpg", None, "Surprise MF", "Download · WAV + MP3", SP + "surprise-mf-digital-download-wav-mp3", "$2"),    ("/images/cover-gummy.jpg", None, "Gummy (One Thing Remix)", "Download · WAV + MP3", SP + "gummy-one-thing-remix-digital-download-wav-mp3", "$2"),
]
LOOKBOOK = [("https://imgproxy.fourthwall.dev/OukxT3c5tCA-lM8JWjbZqDyGyDnkJodCgsSX2c36o4w/w:1920/sm:1/enc/MQ8QmRpzT5sVHfZJ/ath0Zt-mFUbYV-eI/_HrbdpNU_87Db7ov/A0cOKW9lF35Cj4H8/wRUAeffiUDf0ANiT/j609tXW0q9v8R_DT/U3MiXreAaQpnv5qq/2fruA6ihyAQnh6fu/PM4QYRs4sAXQd1PT/cRhPOsqmAr4QfAE5/BlUkYmKlsYQCtVJx/b8ugCiNd8U_bTbJI/w20RzViEnj1DJA3O/etUjmgZV4nr0GnuA/dXRtGzHLA4o.jpg","One Thing Hoodie, back"),("https://imgproxy.fourthwall.dev/46514-dLmXXrBtlCvtBZ3975_nC3CQ5fxS4PVVFgH4U/w:1920/sm:1/enc/eo1YHpkA21LlUrZu/8yQ19y1a2TafVIk3/wC7bH1eDWIJYkAoW/kFy-WQ__6eh0Sshr/FIFS30aQKbIhemPZ/679h2XHCzdVUw0r2/MAcjpTa5eT0pDmo8/1MnMA2mukrz7SgOo/hGprvou_qw6HKJb2/IreVNfzt8Wrz9PX8/UhvVah8ZHwwrGKUs/TQ1GWZvZ68mXsL6p/d6lB4ZqhTrJrMB_z/idaO0SUhpEqyb-wn/wjgb7Yq5mK0.jpg","One Thing Hoodie, front"),
            ("https://imgproxy.fourthwall.dev/_4RTb0iHhyNNPEEdWD4QXcPLpR0c2LmMG9RJA_4no_k/w:1920/sm:1/enc/G5jjPOyxZnaOe9du/aZv0qvALsGupzcPS/emdCZnqpGV46yf5N/LJXJ-0dA7Ww3M2q_/xkFPMhW8rXQHxaPu/BCqmSI4ZCvXhWrgH/RiUf5WXWfLyMmL_7/fxWREBsQo-Uh_n0z/yulVU7M7TkB5mbxk/eZ1ip42FFRIgEFR0/vidjqa1DtTCUZRkB/8Ti1hsET6jHPksSn/MOd9k9xdDDXWdAEx/YaHXtygE1TljQcfV/jHz7rqjX4hs.jpg","One Thing Tee, back"),("https://imgproxy.fourthwall.dev/1Sm1vJP1S8AW4QPJ0me8F768p1wDm1U3E3v0uDD9RJQ/w:1920/sm:1/enc/DeoWBv7S7usv0v0d/Je2MtVowOI-JB8xa/1Tb0if3Zo5J6hD9W/HepYtGyiqvzLVVMw/bhSV15T8SgPCi8lA/xBM2l0glIjVMyU9B/oBGRIokWhagUb2jT/KrGi4rQNVp8-qMc9/5mBXw8MZrDNAThzD/dl0MoksC1scM7tU0/vKCqEhvHwEW_Y0oP/1ZnhY4A0lYNvLBl7/fHkIpxMQiURleOWG/25mkdp1U6ENKaVey/20-R8_2PFW4.jpg","One Thing Tee, front")]

SHOP_LIVE = True
shop_cta = (f'<a class="btn acid" {x(SHOP_URL)}>Shop the full store</a><a class="btn" href="#digital">Music downloads</a>' if SHOP_LIVE else
            f'<a class="btn acid" {x(IG)}>Follow for the drop</a><a class="btn" {x(TT)}>TikTok</a>')
shop_label = "Official store" if SHOP_LIVE else "Merch store · Coming soon"
shop_sub = ("Hoodies, tees, the new Surprise MF and Pop Art shirts, hats, beanies, posters, stickers, downloads and vinyl. Merch is printed to order and shipped to you." if SHOP_LIVE else
            "The new One Thing store is opening any minute. Hoodies, tees and stickers, printed to order. Follow along so you don't miss the drop.")
def product(front, back, name, det, url, price, cover=False):
    alt = det.replace("&amp;", "and")
    cls = ' style="width:78%"' if cover else ""
    imgs = f'<img class="front{" has-back" if back else ""}" src="{front}" alt="{name} – {alt}" loading="lazy"{cls}>'
    if back:
        imgs += f'<img class="back" src="{back}" alt="{name}, back" loading="lazy">'
    return (f'<a class="product" {x(url)}><div class="shot">{imgs}</div>'
            f'<div class="info"><span class="meta">{det}</span><h3>{name}</h3>'
            f'<span class="go" style="display:flex;justify-content:space-between"><span>Buy now</span><span style="color:var(--acid)">{price}</span></span></div></a>')

page("/merch/", "Shop | One Thing – Merch, Music Downloads & Vinyl",
     "Official One Thing store: hoodies, tees, trucker hats, beanies, posters, stickers, music downloads and Hypnosis on vinyl.",
     f'''<section class="page-hero">
  <div class="wrap">
    <div class="label">{shop_label}</div>
    <h1>Rep <span>the wub</span></h1>
    <p class="sub">{shop_sub}</p>
    <div class="btns">{shop_cta}</div>
  </div>
</section>

<section style="padding-top:0;border-top:none" id="apparel">
  <div class="wrap">
    <div class="label">Apparel, hats &amp; prints</div>
    <div class="merch-grid">
      {"".join(product(*p) for p in PRODUCTS)}
    </div>
  </div>
</section>

<section id="digital" class="drip">
  <div class="wrap">
    <div class="head">
      <div><div class="label">Music</div><h2>Download the music</h2></div>
    </div>
    <div class="merch-grid">
      {"".join(product(*p, cover=True) for p in DIGITAL)}
    </div>
  </div>
</section>

<section id="vinyl">
  <div class="wrap album-grid">
    <a {x(HYP_VINYL)}><img src="{IMG['hypnosis']}" alt="Hypnosis on vinyl" loading="lazy"></a>
    <div>
      <div class="label">Vinyl</div>
      <h2>Hypnosis on wax</h2>
      <p class="copy" style="color:var(--muted);margin-top:16px;max-width:44ch">The debut album, pressed to order on vinyl.</p>
      <div class="btns"><a class="btn acid" {x(HYP_VINYL)}>Order the vinyl</a></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="label">Lookbook</div>
    <h2 style="margin-bottom:32px">Worn loud</h2>
    <div class="lookbook">
      {"".join(f'<img src="{f}" alt="{a}" loading="lazy">' for f, a in LOOKBOOK)}
    </div>
  </div>
</section>

{BOOKING}''')

# ---------------------------------------------------------------- old Wix shop URL -> /merch/
old = OUT / "category/all-products/index.html"
old.parent.mkdir(parents=True, exist_ok=True)
old.write_text('<!DOCTYPE html><html><head><meta charset="UTF-8"><meta http-equiv="refresh" content="0; url=/merch/">'
               '<link rel="canonical" href="https://www.broitsonething.com/merch/"><meta name="robots" content="noindex">'
               '<title>Merch moved</title></head><body><a href="/merch/">Merch has moved here.</a></body></html>')

# ---------------------------------------------------------------- 404
page("/join/", "Join the fan list | One Thing", "Get new One Thing music, merch drops and shows first, by email or text.",
     f"""<section class="page-hero"><div class="wrap"><div class="label">One Thing</div><h1>Don't miss <span>a drop</span></h1><p class="sub">New tracks drop frequently. The fan list hears about them first, and you get my Fondue remix free when you join.</p></div></section>
{join_block(big=True)}""", join=False)

page("/free/", "Free Downloads | One Thing", "Free One Thing downloads. Drop your email and get every free track in one pack.",
     f"""<section class="page-hero"><div class="wrap"><div class="label">One Thing</div><h1>Free <span>downloads</span></h1><p class="sub">Every free One Thing track in one pack. Drop your email and the download link is yours.</p></div></section>
{join_block(big=True,
    pitch='''<div class="label">Download gate</div>
      <h2>Get the <span class="acid-t">free pack</span></h2>
      <p>One zip with all the free stuff: remixes, edits and whatever else I've given away. WAV + MP3. You'll also get new music, merch drops and shows first.</p>''',
    success=f'''You're in. Here's your download:<br><a class="btn acid" style="margin-top:14px" href="{FREE_DL}" target="_blank" rel="noopener">Download the free pack</a><br><small style="display:block;margin-top:10px;opacity:.75">The link is in your inbox too.</small>''')}""", join=False, noindex=True)

page("/404.html", "Page not found | One Thing", "This page doesn't exist.",
     '''<section class="page-hero center" style="padding:120px 0">
  <div class="wrap">
    <div class="label" style="justify-content:center">404</div>
    <h1>Lost <span>the drop</span></h1>
    <p class="sub" style="margin:16px auto 0">That page doesn't exist anymore. Try one of these instead.</p>
    <div class="btns" style="justify-content:center">
      <a class="btn acid" href="/">Home</a><a class="btn" href="/music/">Music</a><a class="btn" href="/merch/">Merch</a><a class="btn" href="/presskit/">Press kit</a>
    </div>
  </div>
</section>''', noindex=True)

# ---------------------------------------------------------------- SEO + hosting files
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
urls = ["/", "/music/", "/video/", "/presskit/", "/merch/"]
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(OUT / "CNAME").write_text("www.broitsonething.com\n")
(OUT / "files").mkdir(exist_ok=True)
(OUT / "files/PUT-ZIPS-HERE.txt").write_text(
    "Put these two files in this folder before publishing:\n"
    "  One-Thing-Logo-Files.zip\n  One-Thing-Press-Photos.zip\n"
    "Download them from your current press kit page on Wix before you switch the domain.\n")
print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*") if p.is_file()))
