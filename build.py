"""Render the four static pages using shared navigation and policy layouts."""
from html import escape
from pathlib import Path

DIST = Path(__file__).resolve().parent / "docs"
PLAY = "https://play.google.com/store/apps/details?id=com.novasoftlab.universalremoteapp"
MANAGE = "https://play.google.com/store/account/subscriptions"
REFUND = "https://support.google.com/googleplay/answer/15574897"
EMAIL = "support@novasoftlabs.com"

POLICIES = [
    ("privacy-policy.html", "Privacy Policy", "privacy", "How our remote apps handle device data, advertising, and privacy choices."),
    ("terms-of-use.html", "Terms of Use", "terms", "The terms that apply when you install and use our remote apps."),
    ("subscription-policy.html", "Subscription Policy", "billing", "How Google Play plans renew and how to manage, cancel, or request a refund."),
]

def brand():
    return '<a class="brand" href="./" aria-label="Vexel Apps home"><span class="brand-mark" aria-hidden="true">✦</span><span>Vexel <span class="brand-rest">Apps</span></span></a>'

def document(title, description, body, current=""):
    links = "".join(
        f'<a href="./{url}"' + (' aria-current="page"' if url == current else '') + f'>{name}</a>'
        for url, name, _, _ in POLICIES
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#080e1a">
<title>{escape(title)} | Vexel Apps</title>
<link rel="icon" type="image/png" href="./assets/favicon.png">
<link rel="stylesheet" href="./assets/site.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    {brand()}
    <nav class="main-nav" aria-label="Main navigation">
      <a href="./#apps">Apps</a>
      <a href="./#policies"{' aria-current="true"' if current else ''}>Policies</a>
      <a class="header-contact" href="mailto:{EMAIL}">Support</a>
    </nav>
  </div>
</header>
{body}
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-row">
      {brand()}
      <nav aria-label="Legal">{links}</nav>
    </div>
    <div class="footer-note"><small>© 2026 Vexel Apps</small><small>Product names belong to their respective owners and identify device compatibility.</small></div>
  </div>
</footer>
</body>
</html>"""

def policy_links():
    return "".join(
        f'<a class="policy-tile" href="./{url}"><span class="icon-tile {icon}" aria-hidden="true"><i></i></span>'
        f'<h3>{title}</h3><p>{description}</p><span class="tile-action">Read policy</span></a>'
        for url, title, icon, description in POLICIES
    )

# Logos retain the original artwork and colors from the archived brand assets.
REMOTES = [
    (
        "samsung", "Samsung", "Samsung Smart TV Remote",
        "Compatible Samsung smart TVs running Tizen.",
        "TV brand", "Samsung", "Samsung TVs",
    ),
    (
        "lg", "LG Electronics", "LG Smart TV Remote",
        "Compatible LG smart TVs running webOS.",
        "TV brand", "LG", "LG TVs",
    ),
    (
        "chromecast", "Google Chromecast", "Chromecast & Google TV Remote",
        "Remote controls for Chromecast with Google TV, Google TV Streamer, and compatible Google TV or Android TV models. Other Chromecast models can receive casts.",
        "TV brands with compatible models", "Sony Bravia, TCL, Xiaomi, Philips, Hisense", "Chromecast and Google TV",
    ),
    (
        "roku", "Roku", "Roku Remote",
        "Compatible Roku TVs and Roku streaming players.",
        "TV brands with Roku models", "Roku, TCL, Hisense, Philips, Sharp", "Roku devices",
    ),
    (
        "fire-tv", "Amazon Fire TV", "Fire TV",
        "Fire TV Stick, Fire TV Cube, and smart TVs with Fire TV built in.",
        "TV brands with Fire TV models", "Amazon, Insignia, Toshiba, TCL, Hisense, Panasonic, JVC", None,
    ),
    (
        "apple-tv", "Apple TV 4K", "Apple TV",
        "Apple TV 4K and Apple TV HD connect to compatible TVs over HDMI.",
        "Compatible HDMI TV brands include", "Samsung, LG, Sony, TCL", None,
    ),
]

def remote_cards():
    cards = []
    for slug, logo, title, description, label, brands, play_context in REMOTES:
        if play_context:
            status = '<p class="app-status available">Available in Universal TV Remote</p>'
            action = f'<a href="{PLAY}">View on Google Play<span class="visually-hidden"> for {escape(play_context)}</span></a>'
        else:
            status = '<p class="app-status">App support unconfirmed</p>'
            subject = title.replace(' ', '%20') + '%20remote%20availability'
            action = f'<a href="mailto:{EMAIL}?subject={subject}">Ask about {escape(title)} support</a>'
        cards.append(f"""
    <article class="app-card {slug}">
      <div class="app-logo">
        <img src="./assets/brands/{slug}.webp" alt="{escape(logo)}">
      </div>
      <div class="app-details">
        {status}
        <h3>{escape(title)}</h3>
        <p class="app-description">{escape(description)}</p>
        <dl class="app-brands"><dt>{escape(label)}</dt><dd>{escape(brands)}</dd></dl>
        {action}
      </div>
    </article>""")
    return ''.join(cards)


def landing():
    return f"""<main id="main">
<section class="hero" aria-labelledby="hero-title">
  <picture class="hero-image">
    <source media="(max-width: 700px)" srcset="./assets/remote-mobile.webp">
    <img src="./assets/remote-hero.webp" alt="" width="1536" height="1024" fetchpriority="high">
  </picture>
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <p class="eyebrow">VEXEL APPS / TV REMOTES</p>
      <h1 id="hero-title">Your phone.<br><em>Your remote.</em></h1>
      <p class="hero-description">Check if your TV or streaming device works with the Android remote from Vexel Apps.</p>
      <div class="hero-actions">
        <a class="button primary" href="#apps">Explore remote apps</a>
        <a class="button secondary" href="#policies">View policies</a>
      </div>
    </div>
  </div>
</section>
<section class="app-section wrap" id="apps" aria-labelledby="apps-title">
  <div class="section-heading">
    <p class="eyebrow">TV &amp; STREAMING DEVICES</p>
    <h2 id="apps-title">Find your remote.</h2>
    <p>Check the operating system on your TV. The same TV brand can sell models with different software.</p>
  </div>
  <div class="app-grid">{remote_cards()}
  </div>
  <div class="feature">
    <div class="feature-photo"><img src="./assets/phone-remote.webp" alt="Illustration of an Android phone used as a TV remote" width="780" height="1040" loading="lazy"></div>
    <div class="feature-copy">
      <p class="eyebrow">UNIVERSAL TV REMOTE</p>
      <h2>Find your TV.<br>Start tapping.</h2>
      <p>Connect your phone and compatible TV to the same Wi-Fi, select your TV in the app, and follow the pairing prompt if one appears.</p>
      <a class="button primary" href="{PLAY}">Get it on Google Play</a>
    </div>
  </div>
</section>
<section class="policy-section" id="policies" aria-labelledby="policies-title">
  <div class="wrap">
    <div class="section-heading">
      <p class="eyebrow">POLICY CENTER</p>
      <h2 id="policies-title">Policies for our remote apps.</h2>
    </div>
    <div class="policy-grid">{policy_links()}</div>
  </div>
</section>
<section class="wrap support-bar" aria-labelledby="support-title">
  <div><h2 id="support-title">Need a hand?</h2><p>Send us your TV model and the name of the app you’re using.</p></div>
  <a class="button secondary" href="mailto:{EMAIL}">Contact support</a>
</section>
</main>"""

def policy(page, sections, highlights=""):
    url, title, _, description = page
    toc = "".join(f'<li><a href="#{key}">{heading}</a></li>' for key, heading, _ in sections)
    articles = "".join(f'<section id="{key}" class="policy-article"><h2>{heading}</h2>{content}</section>' for key, heading, content in sections)
    related = "".join(f'<a href="./{link}">{name}</a>' for link, name, _, _ in POLICIES if link != url)
    body = f"""<main id="main" class="legal-main">
  <div class="legal-hero">
    <div class="wrap">
      <a class="breadcrumb" href="./#policies">Policy center</a>
      <h1>{title}</h1>
      <p>{description}</p>
      <small class="draft-label">Draft for review · December 10, 2026</small>
    </div>
  </div>
  <div class="wrap legal-layout">
    <aside class="legal-aside">
      <nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>{toc}</ol></nav>
    </aside>
    <article class="legal-content" aria-label="{title}">{highlights}{articles}
      <section class="legal-related" aria-label="Related policies">{related}</section>
    </article>
  </div>
</main>"""
    return document(title, description, body, url)

SCOPE = "These policies cover Android remote apps from Vexel Apps for Samsung, Chromecast, LG, and Fire TV where offered, including Universal TV Remote &amp; Casting, published on Google Play by Haseeb Ur Rehman (NovaSoft Apps). Features and availability depend on the app and device."

def source(url, label):
    return f'<p class="source-link"><a href="{escape(url, quote=True)}">{label}</a></p>'

def contact(subject="Remote%20app%20support"):
    return f'<a href="mailto:{EMAIL}?subject={subject}">{EMAIL}</a>'

PRIVACY = [
    ("scope", "Who this policy covers", f"<p>{SCOPE}</p><p>In this policy, “we” refers to Vexel Apps. You can contact us about privacy at {contact('Remote%20app%20privacy')}.</p>"),
    ("discovery", "TV discovery and permissions", """
      <p>Wi-Fi remote features use the connection between your phone and a compatible TV or streaming device. To find, identify, pair with, and control it, the app can work with local network addresses, device names or models, connection details, pairing information, and the commands you send. Android may ask for network or device access depending on the app and OS version. You can manage available permissions in Android Settings. Turning off an applicable permission can prevent discovery or pairing.</p>
      <p>Where offered, casting can access the photos, videos, or audio you select for playback on your TV. Screen mirroring uses the screen or audio access you authorize. Voice controls, where available, can use microphone input when you choose to speak. Check the app’s on-screen permission notice for the feature you use.</p>
    """),
    ("admob", "Google AdMob and advertising", f"""
      <p>We use Google AdMob through the Google Mobile Ads SDK to deliver ads in ad-supported versions of our remote apps. Depending on the app’s SDK version, configuration, device settings, and privacy choices, the SDK can collect and share your IP address, interactions with the app or ads, diagnostics such as crash and performance data, and device or account identifiers such as the Android advertising ID or app set ID.</p>
      <p>The SDK can access similar technologies on your device, such as local storage and identifiers. Google uses this information for ad delivery and measurement, analytics, and fraud prevention. Ads may be personalized where permitted and after consent where required. Non-personalized ads can still involve processing for delivery, reporting, or abuse prevention.</p>
      {source("https://policies.google.com/technologies/partner-sites", "How Google uses data from partner apps")}
      {source("https://policies.google.com/privacy", "Google Privacy Policy")}
    """),
    ("choices", "Ad privacy choices", f"""
      <p>For eligible users in the European Economic Area, the United Kingdom, and Switzerland, advertising consent is handled through a consent message where required. The message lets you accept, decline, or manage advertising choices. If your app shows a Privacy Options entry in its settings, use it to review or withdraw consent. Contact {contact('Advertising%20privacy%20choices')} if you need help finding the controls for your version of the app.</p>
      <p>Applicable regional options can include limits on targeted ads or an opt-out of the sale or sharing of personal information. You can also manage the Android advertising ID through your device settings and manage eligible Google ad settings through My Ad Center.</p>
      {source("https://myadcenter.google.com/", "Google My Ad Center")}
    """),
    ("support-purchases", "Support and purchases", f"""
      <p>If you contact us, we receive the email address you use, your message, and any attachments or device details you choose to send. We use this information to reply, troubleshoot, and follow up. Our email or support providers may handle the information to deliver those services.</p>
      <p>For purchases through Google Play, Google handles checkout and payment credentials. The app may use the purchase status and transaction identifiers made available by Google Play to confirm access, restore an eligible purchase, prevent abuse, or help with billing issues.</p>
      {source("https://payments.google.com/payments/apis-secure/get_legal_document?ldo=0&ldt=privacynotice", "Google Payments Privacy Notice")}
    """),
    ("retention", "Security, retention, and deletion", f"""
      <p>The Google Mobile Ads SDK encrypts the data it collects in transit. Support records are retained for as long as needed to respond, resolve an issue, or meet applicable legal, security, fraud-prevention, or dispute-handling needs. Google’s retention rules apply to data it holds for its own services.</p>
      <p>You can clear locally stored app data through Android Settings. To ask for access to, correction of, or deletion of personal data we hold, email {contact('Remote%20app%20data%20request')} with the app name and your request. We may need to verify your identity. If we have to retain certain records, we will explain the applicable reason when responding to your request.</p>
      <p>If your version offers account creation, you can request deletion of your account and associated data using its account controls or the privacy contact above.</p>
    """),
    ("updates", "Changes and contact", f"<p>We will post updates to this policy on this page with the applicable date. For a question about a specific app, permissions, data handling, or your privacy rights, contact {contact('Remote%20app%20privacy')}.</p>")
]

TERMS = [
    ("scope", "Scope and publisher", f"<p>{SCOPE}</p><p>These terms govern your use of the apps. Google Play’s terms also apply to downloads and purchases made through Google Play.</p>"),
    ("license", "Using the apps", """
      <p>You may use the apps for lawful personal use on compatible devices you own or have permission to control. You must have permission to use the local network and to display or transmit any content you choose to cast or mirror.</p>
      <p>Do not use an app to access devices without authorization, interfere with another person’s network or equipment, bypass access controls, or infringe intellectual property rights. Rights that applicable law gives you to use or inspect software continue to apply.</p>
    """),
    ("compatibility", "Compatibility and pairing", """
      <p>Functions vary by TV model, firmware, region, phone, and network setup. Wi-Fi remote features generally need your phone and TV on the same local network. Some models ask you to approve the connection on the TV or enter a pairing code. The Google Play listing identifies compatible devices for the app you choose.</p>
      <p>Samsung, LG, Google, and Amazon own their respective product names and trademarks. We are an independent developer. We use their names to identify compatible devices.</p>
    """),
    ("ads-billing", "Ads and paid features", """
      <p>Ad-supported versions may show advertising through Google AdMob. The <a href="./privacy-policy.html#admob">Privacy Policy</a> explains how Google AdMob handles data and how to find your privacy choices.</p>
      <p>Paid features and purchase types vary by app. For Google Play purchases, the offer and checkout show the current price and benefits. The <a href="./subscription-policy.html">Subscription Policy</a> explains renewals, cancellation, and refund requests.</p>
    """),
    ("availability", "Updates and availability", """
      <p>We may update the apps for compatibility, reliability, or security. A manufacturer, operating system provider, or network change can affect whether a feature works on a particular device. Mandatory consumer rights, including remedies for defective digital products or services, continue to apply.</p>
      <p>To the extent permitted by applicable law, we are responsible for losses caused by our failure to exercise reasonable care where the loss was reasonably foreseeable. Nothing in these terms limits liability or remedies that applicable law protects.</p>
    """),
    ("contact", "Changes and contact", f"<p>We will post revised terms on this page and provide notice of material changes when required. For help with the app or these terms, contact {contact()}.</p>")
]

SUBSCRIPTIONS = [
    ("offers", "Plans and pricing", f"""
      <p>{SCOPE}</p>
      <p>Universal TV Remote &amp; Casting offers monthly and yearly PRO subscriptions and a one-time lifetime PRO purchase. PRO removes ads and unlocks 1080p mirroring. The standard remote buttons are available without PRO. Offers and included features vary by app, country, and account eligibility.</p>
      <p>Before you buy, review the full amount charged, billing interval, whether the plan renews, the features included, and any conditions in the app and Google Play checkout. A one-time purchase has a single charge and does not renew.</p>
    """),
    ("renewal", "Billing and automatic renewal", """
      <p>Google Play processes charges for purchases made through its checkout. Auto-renewing plans charge at the start of each new billing period unless you cancel before renewal. To see your renewal date, payment method, or current plan, sign in to Google Play using the account that made the purchase.</p>
    """),
    ("trials", "Trials and introductory offers", """
      <p>If your app offers a trial or introductory price, review its eligibility, duration, features, the regular price, and when the regular billing begins. An auto-renewing offer converts to the stated paid plan unless you cancel before the promotional period ends. Google Play shows the dates and terms for your offer.</p>
    """),
    ("cancel", "Manage or cancel", f"""
      <ol class="steps"><li>Open <a href="{MANAGE}">Google Play subscriptions</a>, or open Google Play and go to <strong>Profile → Payments &amp; subscriptions → Subscriptions</strong>.</li><li>Sign in with the Google account you used to buy the plan and select the relevant app.</li><li>Choose <strong>Cancel subscription</strong> and follow the prompts until Google Play confirms.</li></ol>
      <p>Uninstalling the app does not cancel your subscription. After cancellation, paid access generally lasts until the current billing period ends. Rules for trials and local cancellation rights can affect the exact end date.</p>
      {source("https://support.google.com/googleplay/answer/7018481", "Google Play cancellation help")}
    """),
    ("refunds", "Refunds and purchase help", f"""
      <p>Cancellation normally stops the next renewal. It does not automatically refund the current billing period. Eligibility depends on Google Play’s refund rules and rights under local law, which may include immediate cancellation or a prorated refund where applicable.</p>
      <p>Use Google Play to request a refund for a Google Play order. For help restoring an eligible purchase, use the original Google account and email {contact('Google%20Play%20purchase%20help')} if your paid access is missing. Include the app name and, if available, your Google Play order number. Keep card and account credentials private.</p>
      {source(REFUND, "Request a refund through Google Play")}
    """),
    ("changes", "Changes and notice", "<p>Google Play or the app will provide applicable notice of price or plan changes and request your consent where required. You can review or cancel your plan through Google Play. We will post changes to this policy on this page.</p>")
]

if __name__ == "__main__":
    DIST.mkdir(exist_ok=True)
    (DIST / "index.html").write_text(document("TV Remote Apps", "Check compatibility for Samsung, LG, Chromecast, Roku, Fire TV, and Apple TV, and find the Vexel Apps policies.", landing()), encoding="utf-8")
    billing_links = f'<div class="billing-actions"><a class="button primary" href="{MANAGE}">Manage Google Play subscriptions</a><a class="button secondary" href="{REFUND}">Request a refund</a></div>'
    for page, sections, highlights in zip(POLICIES, [PRIVACY, TERMS, SUBSCRIPTIONS], ["", "", billing_links]):
        (DIST / page[0]).write_text(policy(page, sections, highlights), encoding="utf-8")
