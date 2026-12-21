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
GHOST_SPOTIFY = "https://open.spotify.com/track/0cEpJCclk80W5kvx1wpDSV"
GHOST_SC = SC + "/ghostify"
GHOST_YT = "https://youtu.be/zN7tHCikMVM"
ST_PRESAVE = "https://distrokid.com/hyperfollow/onething1/sexy-time"
ST_ISO = "2027-01-01T00:00:00-05:00"
ST_SC = SC + "/sexy-time"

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
ST_VIZ = "DJHjSg7rVso"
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
FREE_DL = "https://www.dropbox.com/scl/fi/31vjv08oymbhlv3ar1aal/One-Thing-Free-Pack.zip?rlkey=ygu3kb2dpjehpsuezqe9wacfk&dl=0"
def join_block(big=False, pitch=None, success=None):
    return f"""<section class="ot-join{' ot-join--big' if big else ''}" id="join">
  <div class="wrap ot-join__grid">
    <div class="ot-join__pitch">
      {pitch or """<div class="label">Fan list</div>
      <h2>Get the <span class="acid-t">free pack</span></h2>
      <p>Join the fan list and get five tracks free: my new single Sexy Time (yours before it drops Jan 1), Surprise MF, and my Fondue, Cliche and Rock That Body remixes, as 320 kbps MP3s. Plus new music, merch drops and shows first.</p>"""}
      <div class="ot-join__social"><span>Follow along</span>
        <a class="ot-soc ot-soc--spot" {x(SPOTIFY)}>Spotify</a><a class="ot-soc" {x(TT)}>TikTok</a><a class="ot-soc" {x(IG)}>Instagram</a><a class="ot-soc" {x(YT)}>YouTube</a>
      </div>
    </div>
    <div class="sib-form ot-join__form">
      <div id="sib-form-container" class="sib-form-container">
        <div id="error-message" class="sib-form-message-panel"><div class="sib-form-message-panel__text sib-form-message-panel__text--center"><svg viewBox="0 0 512 512" class="sib-icon sib-notification__icon"><path d="M256 8C119 8 8 119 8 256s111 248 248 248 248-111 248-248S393 8 256 8z"/></svg><span class="sib-form-message-panel__inner-text">Something glitched. Try again in a sec.</span></div></div>
        <div id="success-message" class="sib-form-message-panel"><div class="sib-form-message-panel__text sib-form-message-panel__text--center"><svg viewBox="0 0 512 512" class="sib-icon sib-notification__icon"><path d="M256 8C119 8 8 119 8 256s111 248 248 248 248-111 248-248S393 8 256 8z"/></svg><span class="sib-form-message-panel__inner-text">{success or "You're in. Check your inbox for the free pack."}</span></div></div>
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
    card(ST_PRESAVE, "/images/cover-sexy-time.jpg", "Sexy Time cover art", "Single · Jan 1, 2027", "Sexy Time", "New One Thing single, dropping New Year's Day. Pre-save on Spotify now."),
    card(GHOST_SPOTIFY, "/images/cover-ghostify.jpg", "Ghostify cover art", "New single · Out now", "Ghostify", "Out now on Spotify, SoundCloud and all platforms."),
    card(SC + "/rockthatbody", "/images/cover-rock-that-body.jpg", "Rock That Body (One Thing Remix) cover art", "Remix · Out now", "Rock That Body<br>(One Thing Remix)", "Black Eyed Peas, flipped into dubstep at 145. Free on SoundCloud."),
    card(SC + "/cliche", "/images/cover-cliche.jpg", "Cliche (One Thing Remix) cover art", "Remix · Out now", "Cliche<br>(One Thing Remix)", "Borgeous original, flipped into dubstep. Free on SoundCloud."),
    card(IDFK, IMG["idfk"], "IDFK cover art", "Single · Out now", "IDFK", "Spotify, Beatport and all platforms."),
    card(GUMMY, IMG["gummy"], "Gummy (One Thing Remix) cover art", "Remix · Out now", "Gummy<br>(One Thing Remix)", "Digifits original, remixed by One Thing."),
    card(SC + "/01-everything-loaded", IMG["everything"], "Everything Loaded dubstep edit cover art", "Dubstep edit · SoundCloud", "Everything Loaded", "Free on SoundCloud."),
]
MIXES = [
    card(SC + "/one-thing-riddim-part-3-dj-mix", "/images/cover-riddim-part-3.jpg", "Riddim Part 3 DJ mix cover art", "33 min · New mix", "Riddim Part 3", go="Play"),
    card(SC + "/one-thing-riddim-part-2-dj-mix", "/images/cover-riddim-part-2.jpg", "Riddim Part 2 DJ mix cover art", "34 min · DJ mix", "Riddim Part 2", go="Play"),
    card(SC + "/riddim-part-1", "/images/cover-riddim-part-1.jpg", "Riddim Part 1 DJ mix cover art", "32 min · DJ mix", "Riddim Part 1", go="Play"),
    card(SC + "/october-2026-riddim-dj-mix", IMG["mix_oct"], "October 2026 Riddim DJ Mix cover", "20 min · Oct 2026", "October Riddim Mix", go="Play"),
    card(SC + "/wubsandwich", IMG["mix_wub"], "Wub Sandwich Mix cover", "34 min", "Wub Sandwich", go="Play"),
    card(SC + "/swampy-wubs-mix", IMG["mix_swamp"], "Swampy Wubs Mix cover", "59 min", "Swampy Wubs", go="Play"),
]

COUNTDOWN = f'''<div class="count" data-drop="{ST_ISO}" aria-live="polite">
        <div><b data-k="d">--</b><span>Days</span></div>
        <div><b data-k="h">--</b><span>Hours</span></div>
        <div><b data-k="m">--</b><span>Min</span></div>
        <div><b data-k="s">--</b><span>Sec</span></div>
      </div>'''

SOON = f'''<section class="soon" id="next">
  <div class="wrap soon-grid">
    <img src="/images/cover-sexy-time.jpg" alt="One Thing – Sexy Time single cover art">
    <div>
      <div class="label"><span data-until="{ST_ISO}">Next drop</span><template data-after="{ST_ISO}"><span>New single · Out now</span></template></div>
      <h2>Sexy Time</h2>
      <div class="date">New Year's Day · January 1, 2027 · 12AM</div>
      {COUNTDOWN}
      <div class="btns"><a class="btn hot" {x(ST_PRESAVE)} data-drop-cta="{ST_PRESAVE}">Pre-save on Spotify</a><a class="btn" {x(ST_SC)}>SoundCloud</a><a class="btn" data-until="{ST_ISO}" {x("https://youtu.be/" + ST_VIZ)}>Watch on YouTube</a></div>
      <p class="copy" style="margin-top:18px">Out now: <a {x(GHOST_SPOTIFY)}>Ghostify</a> on Spotify, <a {x(GHOST_SC)}>SoundCloud</a> and <a {x(GHOST_YT)}>YouTube</a>.</p>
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

PRESS = [  # (outlet, where/date, headline, pull line, url)
    ("Perspective on Life", "Netherlands · Dec 6, 2026", "One Thing Drops Heavy Riddim and Brostep Energy on Surprise MF",
     "A playful, glitch-hop groove that slams into a heavy riddim and brostep drop, already proven in live DJ sets.",
     "https://www.perspectiveonlife.nl/2026/12/one-thing-surprise-mf-riddim-dubstep-review.html"),
    ("Beat for Beat", "Brazil · Dec 5, 2026", "One Thing surpreende com a potência de \u201cSurprise MF\u201d",
     "\u201cAn intense track that bets on impact and energy from start to finish.\u201d (translated from Portuguese)",
     "https://beatforbeat.com.br/site/one-thing-surpreende-com-a-potencia-de-surprise-mf/"),
]
def press_block():
    cards = "".join(f'''<a class="press-card" href="{u}" target="_blank" rel="noopener">
      <span class="meta">{o} · {w}</span><h3>{h}</h3><p>{q}</p><span class="go">Read the article</span></a>''' for o, w, h, q, u in PRESS)
    return f'''<section id="press">
  <div class="wrap">
    <div class="head"><div><div class="label">Press</div><h2>In the press</h2></div></div>
    <div class="press-grid">{cards}</div>
  </div>
</section>'''
PRESS_BLOCK = press_block()

# ---------------------------------------------------------------- HOME
page("/", "One Thing | Dubstep Producer & DJ – Cincinnati",
     "One Thing is a dubstep & riddim producer and DJ from Cincinnati. New single Sexy Time out Jan 1. Hypnosis hit #3 on Beatport. Music, merch and booking.",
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
        <p class="new">New mix <a {x(SC + "/one-thing-riddim-part-3-dj-mix")}>Riddim Part 3 – 33 min, 46 tracks, out now</a></p>
        <p class="new" data-until="{ST_ISO}">Next single <a {x(ST_PRESAVE)}>Sexy Time – pre-save, out Jan 1</a> · <a {x(GHOST_SPOTIFY)}>Ghostify out now</a></p>
        <template data-after="{ST_ISO}"><p class="new">New single <a {x(ST_PRESAVE)}>Sexy Time – out now</a></p></template>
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
      <p class="copy" style="color:var(--muted);margin-top:16px;max-width:44ch">New drop: the Nebula hockey jersey. Acid green and hot pink space print, rave checker shoulders, the logo up front and ONE THING 1 on the back. Plus hoodies, tees, trucker hats, beanies, the Surprise MF poster, downloads and vinyl.</p>
      <div class="btns"><a class="btn acid" {x(SP + "one-thing-nebula-hockey-jersey")}>Get the jersey</a><a class="btn" href="/merch/">Shop all merch</a></div>
    </div>
    <div class="pair">
      <a class="product" {x(SP + "one-thing-nebula-hockey-jersey")}><div class="shot"><img class="fill" src="/images/merch/v2/jersey-front.webp" alt="One Thing Nebula Hockey Jersey, front" loading="lazy"></div></a>
      <a class="product" {x(SP + "one-thing-nebula-hockey-jersey")}><div class="shot"><img class="fill" src="/images/merch/v2/jersey-back.webp" alt="One Thing Nebula Hockey Jersey, back with ONE THING 1" loading="lazy"></div></a>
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
     "Watch One Thing DJ live: a 30-minute set on the decks, the Riddim Part 2 mix, official visualizers for Gummy and Fondue (One Thing Remix), crowd clips and new drops. Dubstep, riddim and tearout from Cincinnati, Ohio.",
     f'''<section class="vhero">
  <div class="wrap">
    <div class="label">Video</div>
    <h1>Watch <span>the wub</span></h1>
    <p class="sub">DJ sets, studio sessions and drops from One Thing, the dubstep, riddim and tearout producer out of Cincinnati.</p>
    <div class="feature">
      {yt(f"https://www.youtube.com/embed/{DEMO_VIDEO}?rel=0", "One Thing live DJ set, 30 minutes")}
      <div class="feature-cap">
        <div><span>Live DJ set · 30 minutes</span><b>One Thing on the decks</b></div>
        <a class="btn acid" href="{BOOK_MAIL}">Book One Thing</a>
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
        {yt(f"https://www.youtube.com/embed/{ST_VIZ}?rel=0", "One Thing - Sexy Time official visualizer")}
        <div class="feature-cap">
          <div><span data-until="{ST_ISO}">Visualizer · Early listen · Out Jan 1</span><template data-after="{ST_ISO}"><span>Visualizer · New single</span></template><b>One Thing – Sexy Time</b></div>
          <a class="btn acid" {x(ST_PRESAVE)} data-until="{ST_ISO}">Pre-save</a><template data-after="{ST_ISO}"><a class="btn acid" {x(ST_PRESAVE)}>Listen</a></template>
        </div>
      </div>
      <div class="feature">
        {yt(f"https://www.youtube.com/embed/{GHOST_VIZ}?rel=0", "One Thing - Ghostify official visualizer")}
        <div class="feature-cap">
          <div><span>Visualizer · New single</span><b>One Thing – Ghostify</b></div>
          <a class="btn acid" {x(GHOST_SPOTIFY)}>Listen</a>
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
        {yt(f"https://www.youtube.com/embed/{RP2_MIX}?rel=0", "One Thing - Riddim Part 2 (34 minute riddim mix)")}
        <div class="feature-cap">
          <div><span>DJ mix · 34 minutes · 33 tracks</span><b>One Thing – Riddim Part 2</b></div>
          <a class="btn acid" {x(SC + "/one-thing-riddim-part-2-dj-mix")}>SoundCloud</a>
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
      <div class="fact"><span>Latest release</span><b><a {x(GHOST_SPOTIFY)}>Ghostify</a></b><small>Single · out now (Dec 18)</small></div>
      <div class="fact" data-until="{ST_ISO}"><span>Next drop</span><b><a {x(ST_PRESAVE)}>Sexy Time</a></b><small>Single · January 1, 2027 · pre-save now</small></div>
      <template data-after="{ST_ISO}"><div class="fact"><span>Newest single</span><b><a {x(ST_PRESAVE)}>Sexy Time</a></b><small>Out now (Jan 1, 2027)</small></div></template>
    </div>
  </div>
</section>

<section style="padding:64px 0"><div class="wrap">{QUOTES}</div></section>

{PRESS_BLOCK}

{SMF_REACTS}

{REACTS}

<section>
  <div class="wrap bio-grid">
    <div class="bio">
      <div class="label">Bio</div>
      <h2>Always comes back to the wub</h2>
      <p>One Thing is the dubstep alter ego of Cincinnati producer and multi-instrumentalist Shawn Matthew Silvers.</p>
      <p>The project refuses to sit still. It hops genres without warning, but it always lands back on dubstep. One Thing started releasing music in 2026 with the Jersey club tracks "Drill Type" and "If You Get List (VIP)" and the drum &amp; bass cut "Heartbreaker."</p>
      <p>His debut album, <i>Hypnosis</i>, came out September 4 and climbed to #3 on Beatport's Dubstep Albums chart. His remix of SonReal's "Fondue" became a fan favorite, and he followed with the single <i>IDFK</i> and <i>Gummy (One Thing Remix)</i>. In December he released back-to-back singles: <i>Surprise MF</i> on December 4 and <i>Ghostify</i> on December 18, and he opens 2027 with <i>Sexy Time</i> on January 1.</p>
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
      <div class="player"><span class="meta">New single · Jan 1, 2027</span><h3>Sexy Time</h3><p>The newest One Thing single.</p>{sc_player("sexy-time")}</div>
      <div class="player"><span class="meta">Single · Dec 18</span><h3>Ghostify</h3><p>Out now.</p>{sc_player("ghostify")}</div>
      <div class="player"><span class="meta">New DJ mix · 33 minutes</span><h3>Riddim Part 3</h3><p>46 tracks of riddim, no breaks.</p>{sc_player("one-thing-riddim-part-3-dj-mix")}</div>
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
M = "/images/merch/v2/"
PRODUCTS = [  # (front image, hover image or None, name, details, product url, price)
    # apparel photos: Fourthwall product shots saved in Merch/Clothing 12-14, resized to 900x1200 webp in /images/merch/v2/
    (M+"jersey-front.webp", M+"jersey-back.webp", "One Thing Nebula Hockey Jersey", "New · All-over print · ONE THING 1 on the back", SP + "one-thing-nebula-hockey-jersey", "$65"),
    (M+"smf-tee-front-clean.webp", M+"smf-tee-model.webp", "Surprise MF Tee", "Red · Face stencil front, hand on upper back", SP + "surprise-mf-shirt", "$28"),
    (M+"popart-tee-front-clean.webp", M+"popart-tee-model.webp", "One Thing Pop Art Tee", "White · Pop art grid front, logo on upper back", SP + "one-thing-pop-art-white-tee", "$30"),
    (M+"hoodie-front-clean.webp", M+"hoodie-model.webp", "One Thing Hoodie", "Black · Logo front, hand back", SP + "one-thing-black-hoodie", "$45"),
    (M+"tee-front-clean.webp", M+"tee-model.webp", "One Thing Tee", "Black · Logo front, hand back", SP + "one-thing-black-tee", "$30"),
    (M+"trucker-front-clean.webp", M+"trucker-model.webp", "One Thing Trucker Hat", "Black / grey mesh · Embroidered hand", SP + "one-thing-trucker-hat", "$32"),
    (M+"beanie-front-clean.webp", M+"beanie-model.webp", "One Thing Beanie", "Black cuffed knit · Embroidered hand", SP + "one-thing-beanie", "$26"),
    ("/images/merch/poster-surprise-mf.webp", None, "Surprise MF Poster", "Art print · Matte paper", SP + "surprise-mf-poster", "$15"),
]
DIGITAL = [
    ("/images/cover-hypnosis.jpg", None, "Hypnosis – Full Album", "Download · WAV", SP + "hypnosis-album-digital-download-wav", "$10"),
    ("/images/cover-idfk.jpg", None, "IDFK", "Download · WAV + MP3", SP + "idfk-digital-download-wav-mp3", "$2"),
    ("/images/cover-ghostify.jpg", None, "Ghostify", "New · Download · WAV + MP3", SP + "ghostify-digital-download-wav-mp3", "$2"),
    ("/images/cover-surprise-mf.jpg", None, "Surprise MF", "Download · WAV + MP3", SP + "surprise-mf-digital-download-wav-mp3", "$2"),    ("/images/cover-gummy.jpg", None, "Gummy (One Thing Remix)", "Download · WAV + MP3", SP + "gummy-one-thing-remix-digital-download-wav-mp3", "$2"),
]
LOOKBOOK = [(M+"jersey-collar.webp","Nebula hockey jersey, rave checker yoke and collar"),(M+"hoodie-back-model.webp","One Thing Hoodie, back"),
            (M+"smf-tee-back-model.webp","Surprise MF Tee, back"),(M+"trucker-model-2.webp","One Thing Trucker Hat"),
            (M+"jersey-cuff.webp","Nebula hockey jersey, striped cuff and hem"),(M+"tee-back-model.webp","One Thing Tee, back"),
            (M+"popart-tee-back-model.webp","Pop Art Tee, back"),(M+"beanie-model-2.webp","One Thing Beanie")]

SHOP_LIVE = True
shop_cta = (f'<a class="btn acid" {x(SHOP_URL)}>Shop the full store</a><a class="btn" href="#digital">Music downloads</a>' if SHOP_LIVE else
            f'<a class="btn acid" {x(IG)}>Follow for the drop</a><a class="btn" {x(TT)}>TikTok</a>')
shop_label = "Official store" if SHOP_LIVE else "Merch store · Coming soon"
shop_sub = ("The new Nebula hockey jersey, hoodies, tees, the Surprise MF and Pop Art shirts, hats, beanies, posters, downloads and vinyl. Merch is printed to order and shipped to you." if SHOP_LIVE else
            "The new One Thing store is opening any minute. Hoodies, tees and stickers, printed to order. Follow along so you don't miss the drop.")
def product(front, back, name, det, url, price, cover=False):
    alt = det.replace("&amp;", "and")
    cls = ' style="width:78%"' if cover else ""
    fill = " fill" if front.startswith(M) else ""
    imgs = f'<img class="front{fill}{" has-back" if back else ""}" src="{front}" alt="{name} – {alt}" loading="lazy"{cls}>'
    if back:
        imgs += f'<img class="back{fill}" src="{back}" alt="{name}, {'back' if 'back' in back else 'worn'}" loading="lazy">'
    return (f'<a class="product" {x(url)}><div class="shot">{imgs}</div>'
            f'<div class="info"><span class="meta">{det}</span><h3>{name}</h3>'
            f'<span class="go" style="display:flex;justify-content:space-between"><span>Buy now</span><span style="color:var(--acid)">{price}</span></span></div></a>')

page("/merch/", "Shop | One Thing – Merch, Music Downloads & Vinyl",
     "Official One Thing store: hoodies, tees, trucker hats, beanies, posters, music downloads and Hypnosis on vinyl.",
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
     f"""<section class="page-hero"><div class="wrap"><div class="label">One Thing</div><h1>Don't miss <span>a drop</span></h1><p class="sub">New tracks drop frequently. The fan list hears about them first, and you get five tracks free when you join, including the new single Sexy Time.</p></div></section>
{join_block(big=True)}""", join=False)

page("/free/", "Free Downloads | One Thing", "Free One Thing downloads. Drop your email and get every free track in one pack.",
     f"""<section class="page-hero"><div class="wrap"><div class="label">One Thing</div><h1>Free <span>downloads</span></h1><p class="sub">Five free One Thing tracks in one pack, including the new single Sexy Time. Drop your email and the download link is yours.</p></div></section>
{join_block(big=True,
    pitch='''<div class="label">Download gate</div>
      <h2>Get the <span class="acid-t">free pack</span></h2>
      <p>Surprise MF plus my Fondue, Cliche and Rock That Body remixes in one zip, 320 kbps MP3. You'll also get new music, merch drops and shows first.</p>''',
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
