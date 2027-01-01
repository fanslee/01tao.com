# -*- coding: utf-8 -*-
"""Site-wide constants for 01tao.com."""

SITE = {
    "name": "01tao",
    "base": "https://01tao.com",
    "adsense": "ca-pub-6287873141294419",
    # Set to False to remove the AdSense loader, every ad unit and ads.txt from the build.
    "ads": True,
    # Ad unit slot ids from AdSense (Ads > By ad unit). Two units are used:
    #   in_article -> "In-article" unit, shown inside long guides
    #   display    -> "Display" / responsive unit, shown in the other slots
    # Leave a value empty and the build writes a labelled placeholder instead of an
    # empty <ins>, so nothing looks broken before the units are created.
    "ad_slots": {
        "in_article": "4111151735",   # dedicated 01tao.com unit, used mid-article
        "display": "1659971169",      # dedicated 01tao.com unit, used at full block width
    },
}

# The two editions of the site. English is the default and lives at the root; the Cantonese
# edition lives under /zh/ and is written in Traditional characters, because the readers it
# is for are Chinese Americans who read Traditional rather than Simplified.
LANGUAGES = [
    {"code": "en", "html": "en-US", "hreflang": "en", "label": "English", "short": "EN"},
    {"code": "zh", "html": "zh-Hant-HK", "hreflang": "zh-Hant", "label": "廣東話",
     "short": "廣東話"},
]

# The three claims in the homepage statement band, in order.
STATEMENT = [
    ("The gap is a script",
     "In survey after survey, men finish and women do not: roughly 95 percent against roughly 65 "
     "percent. That number does not measure anatomy. It measures a script that treats penetration as "
     "the main event and clitoral stimulation as the warm-up. Scripts can be rewritten, and this "
     "library rewrites it on every other page."),
    ("Asking is a skill",
     "Women are trained to manage other people's disappointment, which makes a direct request feel "
     "rude. It is not. Saying what you want, in four words, without apologizing for it first, is the "
     "highest-return skill in this library, and it is learnable in an afternoon."),
    ("Equality is the baseline",
     "Sexual equality is not a favor one partner grants the other. It is the default: both people's "
     "pleasure counts, refusal costs nothing, and the end of an encounter is a decision rather than a "
     "reflex. Anything less is a hierarchy wearing the word intimacy."),
]

# The five rules that the 0-1-2-3 sequence turns into, used on the homepage
# and on the philosophy page.
ETHIC = [
    {
        "rule": "Nothing happens at zero",
        "text": "Zero is the state before anything has been agreed. It is not a rejection and it is "
                "not a mood, it is a place where nothing has been assumed yet. Consent lives here: "
                "every step forward is a new yes, not the extension of an old one.",
    },
    {
        "rule": "Know your one",
        "text": "One is you, whole, before anyone else is involved. You cannot describe what you want "
                "if you cannot describe what you have. Learn the map of your own body, your own "
                "cycle or rhythm, your own limits, and your own history.",
    },
    {
        "rule": "Meet as two, not as rank",
        "text": "Two is the meeting of two poles. Yin and yang are not better and worse, they are "
                "different and complementary. Most sexual trouble comes from turning difference "
                "into a hierarchy: higher desire wins, faster wins, the one who asks less wins.",
    },
    {
        "rule": "Care for the third",
        "text": "When two things meet, a third thing appears: a relationship, a habit, a trust, "
                "sometimes a child. That third thing needs maintenance. Treat it as real and it "
                "will hold; treat it as automatic and it will not.",
    },
    {
        "rule": "Consider the ten thousand",
        "text": "Ten thousand things is the world you live in: other people, your community, the "
                "health system, the law, the generation after you. Private decisions still land in "
                "public consequences. Good sexual health is never only personal.",
    },
]
