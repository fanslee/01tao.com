# -*- coding: utf-8 -*-
"""Search and retrieval metadata for every guide.

Two jobs, kept in one place so a page cannot drift between them:

  * SEO: the keyword-first title and a 140 to 160 character description. The <h1> stays
    literary; the <title> is what a search engine shows, so it leads with the phrase people
    type, not with the phrase we like.
  * GEO: the short answer. Generative engines quote a self-contained sentence far more often
    than they quote a paragraph that only works inside the page, so every override carries one
    answer that can be lifted alone.

Primary phrases below come from the way the query is actually written in the US: "how to
orgasm", "how to reach orgasm", "cant orgasm", "orgasm gap", "pelvic floor exercises for sex".
A phrase is never stuffed: it appears in the title, once in the first hundred words, and in a
heading, and that is all.
"""

# slug -> override. Anything not listed falls back to the article's own title and summary,
# which is deliberate: only pages worth optimising get hand-written copy.
OVERRIDES = {
    "orgasm-anatomy": {
        "kw": "what happens during an orgasm",
        "title": "What Happens During an Orgasm, Second by Second",
        "desc": "What happens during an orgasm: the reflex arc, the muscles that fire, the "
                "hormones released, and why the clitoris is the reliable route for most women.",
        "answer": "An orgasm is a reflex, not a performance: rhythmic contractions of the pelvic "
                  "floor and uterus, a surge of oxytocin and prolactin, and a brief refractory "
                  "period. Most women reach it through clitoral stimulation rather than "
                  "penetration alone.",
    },
    "orgasm-gap": {
        "kw": "orgasm gap",
        "title": "The Orgasm Gap: What the Data Actually Shows",
        "desc": "The orgasm gap in numbers: 95 percent of heterosexual men usually orgasm versus "
                "65 percent of women, why the gap closes in other pairings, and what changes it.",
        "answer": "In a US national sample, about 95 percent of heterosexual men usually orgasm "
                  "during sex, compared with about 65 percent of heterosexual women. The gap "
                  "narrows sharply for women with female partners, which points at practice "
                  "rather than anatomy.",
    },
    "pleasure-anatomy": {
        "kw": "clitoris anatomy",
        "title": "Clitoris Anatomy: The Map Most People Were Never Given",
        "desc": "Clitoris anatomy without euphemism: glans, hood, bulbs, crura and the internal "
                "structure that wraps the vagina, what each part responds to, and how to use it.",
        "answer": "The clitoris is not a button. The visible glans is the tip of a larger structure "
                  "with bulbs and crura that wrap the vaginal canal, which is why internal pressure "
                  "and external touch can both produce orgasm.",
    },
    "arousal-anatomy": {
        "kw": "sexual arousal",
        "title": "Sexual Arousal: How the Response Cycle Really Works",
        "desc": "Sexual arousal explained: blood flow, lubrication, the four phases, why arousal "
                "and desire do not arrive together, and what interrupts the cycle in real life.",
        "answer": "Arousal is a blood-flow event with a mental overlay. Lubrication and swelling can "
                  "arrive without desire, and desire can arrive without either, which is why "
                  "'responsive desire' is normal rather than a disorder.",
    },
    "female-anatomy": {
        "kw": "female anatomy",
        "title": "Female Anatomy: A Map, Not a Mystery",
        "desc": "Female anatomy with correct names: vulva, vestibule, urethra, vagina, cervix, "
                "uterus, clitoris, plus what each part does during sex and what is normal variation.",
        "answer": "The vulva is the outside, the vagina is the canal, and the clitoris runs under "
                  "both. Normal variation covers labia length, colour, discharge, and smell; almost "
                  "nothing there is a defect.",
    },
    "male-anatomy": {
        "kw": "male anatomy",
        "title": "Male Anatomy: Structure, Variation, and What It Means for Sex",
        "desc": "Male anatomy from the outside in: penis, foreskin, scrotum, testes, prostate "
                "and pelvic floor, the variation that is normal, and which parts matter for "
                "pleasure.",
        "answer": "Most of the penis is internal, the prostate sits behind the pubic bone and can be "
                  "stimulated through the rectal wall, and curvature, size and foreskin vary far "
                  "more than any diagram suggests.",
    },
    "positions": {
        "kw": "best sex positions for female orgasm",
        "title": "Best Sex Positions for Female Orgasm, Ranked",
        "desc": "Best sex positions for female orgasm, scored for clitoral contact and angle: "
                "coital alignment, pillow under the hips, and what to change if it hurts.",
        "answer": "The positions that most often produce orgasm keep the clitoris in contact and "
                  "the angle shallow: coital alignment, a pillow under the hips, cowgirl leaning "
                  "forward, and side-lying facing. Depth is not the variable that matters.",
    },
    "movement": {
        "kw": "pelvic floor exercises for better sex",
        "title": "Pelvic Floor Exercises for Better Sex: Yoga and Pilates",
        "desc": "Pelvic floor exercises for better sex, with doses: ten five-second holds, ten "
                "quick flicks, ten releases, plus a ten-minute yoga sequence and six Pilates moves.",
        "answer": "Pelvic floor work means both directions: ten five-second holds, ten quick "
                  "flicks, and ten complete releases, plus hip mobility from bridge, happy baby and "
                  "a supported squat, ten minutes a day.",
    },
    "foundation": {
        "kw": "what affects sex drive",
        "title": "Sleep, Food, Alcohol: What Actually Affects Sex Drive",
        "desc": "What affects sex drive, ranked: sleep, alcohol, stress, diet pattern, then "
                "supplements. The Mediterranean pattern, six nutrients worth testing, and a daily "
                "template.",
        "answer": "Sleep is the largest lever on desire and it costs nothing: seven to nine hours "
                  "with a fixed wake time. Alcohol raises expectation while lowering response, and "
                  "no supplement improves sex in a body that is not deficient.",
    },
    "men": {
        "kw": "male orgasm",
        "title": "Male Orgasm and Pleasure Without the Performance",
        "desc": "Male orgasm without the scoreboard: arousal that does not match erection, the "
                "five to six minute median, delayed ejaculation, prostate pleasure, and condom fit.",
        "answer": "The median time to ejaculation during penetration is about five to six minutes, "
                  "so duration is a bad measure of good sex. Erection quality is a vascular report, "
                  "and unwanted early finishing is usually a rhythm problem before it is a medical one.",
    },
    "masturbation": {
        "kw": "how to masturbate",
        "title": "How to Masturbate: Learning Your Own Body First",
        "desc": "How to masturbate as practice rather than a shortcut: the arousal map, pressure "
                "and pace, toys, the grip problem, and how solo learning transfers to partnered sex.",
        "answer": "Masturbation is how most people learn their own arousal map: which part, what "
                  "pressure, what pace. Practising variety rather than one fast routine is what "
                  "makes it transfer to sex with someone else.",
    },
    "asking-for-what-you-want": {
        "kw": "how to ask for what you want in bed",
        "title": "How to Ask for What You Want in Bed, in Four Words",
        "desc": "How to ask for what you want in bed: sentence templates that work, timing, "
                "handling a no, and why apologising first halves the chance of getting it.",
        "answer": "Say the thing plainly, early, and without an apology in front of it: 'slower', "
                  "'more to the left', 'I want your hand'. Specific, present-tense requests land; "
                  "requests framed as a complaint do not.",
    },
    "desire-discrepancy": {
        "kw": "mismatched libido",
        "title": "Mismatched Libido: When One Wants More Than the Other",
        "desc": "Mismatched libido handled honestly: responsive versus spontaneous desire, the "
                "pursuer-withdrawer loop, scheduling without resentment, and when to see a clinician.",
        "answer": "Different desire levels are normal and rarely a verdict on love. The workable "
                  "frame is responsive desire, which means arranging conditions rather than waiting "
                  "for spontaneous wanting.",
    },
    "pain-with-sex": {
        "kw": "pain during sex",
        "title": "Pain During Sex: Causes and What to Do About It",
        "desc": "Pain during sex, taken seriously: vulvodynia, vaginismus, pelvic floor tension, "
                "endometriosis, infection, and the clinician visit that actually gets answers.",
        "answer": "Pain during sex is a symptom, not a threshold to push through. The common causes "
                  "are pelvic floor tension, vulvar skin conditions, infection, and endometriosis, "
                  "and each has a treatment that is not endurance.",
    },
    "contraception": {
        "kw": "birth control options",
        "title": "Birth Control Options Compared, With Failure Rates",
        "desc": "Birth control options with real failure rates: IUDs, implant, pill, patch, ring, "
                "shot, condoms, withdrawal, plus side effects and what to do when one does not fit.",
        "answer": "Typical-use failure rates separate the methods: IUDs and the implant sit under "
                  "one percent per year, the pill around seven percent, condoms around thirteen "
                  "percent, and withdrawal higher still.",
    },
    "sti-testing": {
        "kw": "STI testing",
        "title": "STI Testing: What to Get, When, and What It Costs",
        "desc": "STI testing without shame: which infections to test for, the window periods, "
                "which tests are urine versus swab versus blood, and how to read a result.",
        "answer": "A standard screen covers chlamydia, gonorrhoea, syphilis and HIV, with window "
                  "periods of roughly two weeks to three months depending on the test. Testing is "
                  "routine preventive care, not an accusation.",
    },
    "consent-as-practice": {
        "kw": "consent",
        "title": "Consent as a Practice, Not a Formality",
        "desc": "Consent as an ongoing practice: what a real yes sounds like, how to check in "
                "mid-encounter, what to do when someone freezes, and why silence is not agreement.",
        "answer": "Consent is a continuous practice, not a signature: an enthusiastic, specific yes "
                  "that can be withdrawn at any point. Silence, freezing, or going along with it is "
                  "not consent.",
    },
    "menopause": {
        "kw": "sex during menopause",
        "title": "Sex During Menopause: What Changes and What Helps",
        "desc": "Sex during menopause: vaginal dryness and atrophy, local oestrogen, lubricants, "
                "desire shifts, sleep disruption, and what actually restores comfortable sex.",
        "answer": "Most menopausal sexual difficulty is treatable: local oestrogen restores vaginal "
                  "tissue, lubricant handles friction, and desire changes respond to sleep, "
                  "strength training and a partner who is not in a hurry.",
    },
    "intimacy-after-60": {
        "kw": "sex after 60",
        "title": "Sex After 60: What Stays, What Changes, What Helps",
        "desc": "Sex after 60 without the assumptions: erection changes, dryness, medication "
                "effects, the pace that works, and why frequency is the wrong measure.",
        "answer": "Sex after 60 usually changes shape rather than ending: more time, more manual "
                  "and oral contact, and attention to medication side effects and dryness. "
                  "Frequency falls; satisfaction does not have to.",
    },
    "porn-literacy": {
        "kw": "porn literacy",
        "title": "Porn Literacy: What to Keep and What to Unlearn",
        "desc": "Porn literacy: what pornography teaches accurately, what it edits out, how it "
                "shapes expectations, and the questions worth asking about your own use.",
        "answer": "Porn is edited footage made for a camera, not a record of how sex happens: it "
                  "compresses time, omits lubrication and negotiation, and centres male finishing. "
                  "Use it as fantasy material, not as a manual.",
    },
    "disclosure": {
        "desc": "Telling a partner about an STI, a diagnosis, or a history, without rehearsing "
                "the worst version: what you owe, what you do not, and the scripts that work.",
    },
    "myths": {
        "desc": "The myths that survive every sex education class, taken apart one at a time: "
                "hymens, size, virginity, blue balls, and the numbers behind each claim.",
    },
}

# The pillar page answers the site's core query. These are the guides that link into it and
# receive links back, which is what makes the cluster legible to a crawler and to a model.
PILLAR_SLUG = "how-to-orgasm"

PILLAR_SPOKES = [
    "orgasm-anatomy", "orgasm-gap", "pleasure-anatomy", "arousal-anatomy", "positions",
    "movement", "foundation", "men", "masturbation", "asking-for-what-you-want",
    "pain-with-sex", "desire-discrepancy", "menopause", "porn-literacy",
]


def clip(text, limit):
    """Trim to a word boundary, so a description never ends mid-word."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "."


def meta_for(a):
    """Title, description, keyword and short answer for one guide."""
    o = OVERRIDES.get(a["slug"], {})
    title = o.get("title") or a["title"]
    kw = o.get("kw") or ""
    desc = o.get("desc") or clip(a["summary"], 158)
    answer = o.get("answer") or ""
    if not answer and a.get("key_points"):
        answer = a["key_points"][0]
    return {"title": title, "desc": desc, "kw": kw, "answer": answer}
