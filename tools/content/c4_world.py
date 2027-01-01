# -*- coding: utf-8 -*-
"""Book 4 — World. Ten thousand things: culture, media, parents, systems, law, community."""

CHANNEL = {
    "num": "10,000",
    "idx": "4",
    "key": "world",
    "name": "World",
    "label": "Ten thousand",
    "dek": "Private decisions land in public systems: media, schools, clinics, law, and the "
           "generation after you. This is the book about context.",
    "intro": [
        "Three gives rise to ten thousand. Once people have bodies, partners, and households, there is "
        "culture: what gets taught, what gets sold, what gets prosecuted, and what gets treated.",
        "This book is the outside view. It covers the media that shapes expectations, the parents who "
        "shape vocabulary, the clinics and costs that shape access, and the laws that decide whose "
        "behavior is a crime.",
        "Read it last, but do not skip it. Individual health is downstream of all of this.",
    ],
    "articles": [],
}

ARTICLES = [
    {
        "slug": "porn-literacy",
        "title": "Porn Literacy: Reading Fantasy as Fantasy",
        "dek": "The problem is not that people watch. It is that nobody teaches them what they are "
               "watching, so the editing gets mistaken for a standard.",
        "summary": "What pornography does and does not teach, how it shapes expectations, and the "
                   "questions that turn it into something you can think about rather than imitate.",
        "minutes": 6,
        "date": "2027-01-01",
        "lead": "Pornography is a produced genre with casting, lighting, editing, and a commercial "
                "incentive to escalate. Treating it as instruction is like treating a heist film as a "
                "career guide, and the specific harm is that the pacing and the bodies are not real.",
        "key_points": [
            "Porn depicts a small, repetitive set of acts, with almost no negotiation, contraception, "
            "or aftercare shown.",
            "Condomless sex is overrepresented, which shapes perceived norms.",
            "Most viewers distinguish fantasy from expectation; the ones who struggle are usually the "
            "ones with no other source of information.",
            "The useful skill is critique, not abstinence.",
        ],
        "sections": [
            {"h2": "What it does not show",
             "blocks": [
                 {"list": [
                     "Consent conversations, which are cut because they slow the scene.",
                     "Lubricant, warm-up, and the ordinary messiness of real bodies.",
                     "Contraception and barrier use, which is rare relative to real practice.",
                     "The orgasm gap: the acts shown are far more reliable for one body than the other.",
                 ]},
             ]},
            {"h2": "What the research shows",
             "paras": [
                 "Correlational studies link higher consumption with somewhat less realistic beliefs "
                 "about sex, more anxiety about performance, and lower satisfaction in some samples. "
                 "Causality is contested and effect sizes are modest.",
                 "The clearer finding is about information gaps: adolescents whose only sex education is "
                 "pornography infer norms from it directly, because they have no counterweight.",
             ]},
            {"h2": "How to read it",
             "paras": [
                 "Ask three questions of anything you watch: who is this made for, what was left out, "
                 "and would I want this to happen to me without discussion. Those three questions move "
                 "the material from instruction to fiction.",
                 "If watching has become compulsive, meaning it displaces sleep, work, or relationships "
                 "and you want to stop but cannot, that is a behavioral health issue with treatments, "
                 "not a moral one.",
             ]},
        ],
        "related": ["myths", "sex-ed-for-parents", "digital-privacy"],
    },
    {
        "slug": "sex-ed-for-parents",
        "title": "Sex Education at Home: A Parent's Script",
        "dek": "Children who get accurate information early delay sexual activity and report fewer "
               "risky encounters. The discomfort belongs to the adult, not the child.",
        "summary": "Age-appropriate ways to talk about bodies, consent, and sex at each stage, plus the "
                   "sentences that make it easier to keep the conversation open.",
        "minutes": 6,
        "date": "2027-01-01",
        "lead": "The evidence on parent-child communication is consistent: accurate, early, ongoing "
                "conversation is associated with later sexual debut, more condom and contraception use, "
                "and better self-protection. Silence does not delay anything. It only relocates the "
                "information to less reliable sources.",
        "key_points": [
            "Use correct names from the start; it prevents both shame and confusion.",
            "Answer the question asked, briefly, and let them come back.",
            "Consent can be taught at three years old with tickling and hugs.",
            "It is fine to say you do not know and to come back with an answer.",
        ],
        "sections": [
            {"h2": "By age",
             "blocks": [
                 {"table": {
                     "head": ["Age", "What to cover", "How it sounds"],
                     "rows": [
                         ["2–5", "Body part names, privacy, consent for touch",
                          "\"Your vulva, your penis. Nobody touches it unless you say yes and it is "
                          "for health.\""],
                         ["6–9", "Reproduction basics, puberty preview, differences between bodies",
                          "\"A baby grows in a uterus. Here is the book; ask me anything.\""],
                         ["10–12", "Puberty in detail, periods, hygiene, emotional changes",
                          "\"Your body is about to change on its own schedule, and that is normal.\""],
                         ["13–15", "Sex, consent, contraception, STIs, online safety",
                          "\"Condoms prevent pregnancy and infections. Here is how they work, and I "
                          "will buy them without asking questions.\""],
                     ]}},
             ]},
            {"h2": "The sentences that keep it open",
             "paras": [
                 "The goal is not one conversation but a channel that stays open. Three habits do most "
                 "of the work: answer without a lecture, do not react with shock, and say thank you for "
                 "asking.",
                 "A parent who says \"that is a good question, let me think and get back to you\" is "
                 "more useful than one who improvises a moral lesson.",
             ]},
            {"h2": "The uncomfortable part",
             "paras": [
                 "Your discomfort will be visible and it will teach more than your words. Practicing "
                 "the vocabulary alone, out loud, in advance is the single most effective preparation, "
                 "because fluency is the difference between a conversation and an ordeal.",
             ]},
        ],
        "related": ["language-of-sex", "myths", "consent-culture-law"],
    },
    {
        "slug": "myths",
        "title": "Nine Myths That Refuse to Die",
        "dek": "Each of these has been tested and answered. Each is still circulating in schools, group "
               "chats, and clinic waiting rooms.",
        "summary": "Nine persistent sexual health myths, the evidence against each, and where they "
                   "probably came from.",
        "minutes": 6,
        "date": "2027-01-01",
        "lead": "Myths survive because they are useful to someone: they justify a rule, sell a product, "
                "or spare an adult an awkward conversation. Correcting them is a public health "
                "activity, not a pedantic one.",
        "key_points": [
            "Douching increases infection risk rather than preventing it.",
            "The hymen is not a reliable indicator of anything.",
            "Pulling out is considerably less effective than commonly assumed, and precum contains sperm.",
            "You cannot tell whether someone has an STI by looking, and neither can a clinician.",
        ],
        "sections": [
            {"h2": "The list",
             "blocks": [
                 {"list": [
                     "1. \"You can tell if someone has an STI by looking.\" Most infections are "
                     "invisible. Only testing answers it.",
                     "2. \"Douching keeps you clean.\" It disrupts the vaginal environment and raises "
                     "the risk of bacterial vaginosis and pelvic infection.",
                     "3. \"The hymen proves virginity.\" It is a ring of tissue that varies enormously "
                     "and can be absent from birth.",
                     "4. \"Withdrawal is safe enough.\" Typical-use failure is around 20 percent a year.",
                     "5. \"You cannot get pregnant during your period.\" Possible, though unlikely, "
                     "because sperm survive for days.",
                     "6. \"Men always want sex and women want it less.\" Measured desire overlaps "
                     "heavily between groups; the difference is in willingness to report and in "
                     "culturally permitted expression.",
                     "7. \"Condoms ruin sensation, so they are not worth it.\" Thin latex and correct "
                     "lubrication close most of the gap, and the comparison should include the "
                     "consequences being avoided.",
                     "8. \"If it hurts, you are not relaxed.\" Pain is a symptom with a cause and a "
                     "treatment, not a character judgment.",
                     "9. \"Masturbation causes weakness, blindness, or later dysfunction.\" All "
                     "nineteenth-century moralism. No evidence supports any of it.",
                 ]},
             ]},
            {"h2": "Why correction fails",
             "paras": [
                 "Debunking alone rarely changes belief, because the myth is usually doing emotional "
                 "work. The effective version substitutes a usable behavior rather than just deleting "
                 "the claim: not \"douching is bad\" but \"here is what to do instead.\"",
                 "That is the standard to hold this site to as well. Corrections should come with "
                 "replacements.",
             ]},
        ],
        "related": ["porn-literacy", "sex-ed-for-parents", "genital-care"],
    },
    {
        "slug": "healthcare-navigation",
        "title": "Getting Care: Clinics, Costs, and What to Say",
        "dek": "Most people delay sexual health care for two reasons: they do not know where to go, "
               "and they do not know what to say. Both are solvable in ten minutes.",
        "summary": "Where to get sexual health care, how to ask for specific tests, what things cost, "
                   "and scripts for the front desk.",
        "minutes": 6,
        "date": "2027-01-01",
        "lead": "The gap between needing care and getting it is usually administrative rather than "
                "medical. Knowing the categories of provider and the four sentences that open a "
                "conversation removes most of that gap.",
        "key_points": [
            "Sexual health clinics, primary care, school health services, and teleheath all handle "
            "routine testing.",
            "You can ask for specific tests by name.",
            "Confidentiality rules vary by age and country; ask directly before you disclose.",
            "Free and low-cost options exist in almost every system and are underused.",
        ],
        "sections": [
            {"h2": "Where to go",
             "blocks": [
                 {"table": {
                     "head": ["Need", "Best first stop", "Notes"],
                     "rows": [
                         ["Routine STI testing", "Sexual health clinic or primary care",
                          "Sliding-scale pricing is common"],
                         ["Contraception", "Primary care, clinic, or pharmacy depending on country",
                          "Long-acting methods usually need an appointment"],
                         ["Pain with sex", "Clinician with pelvic pain experience, then pelvic floor PT",
                          "Ask for the referral explicitly"],
                         ["Urgent symptoms", "Same-day clinic or emergency care",
                          "Fever with pelvic or testicular pain is urgent"],
                     ]}},
             ]},
            {"h2": "What to say",
             "blocks": [
                 {"list": [
                     "\"I would like a full STI screen including throat and rectal swabs.\"",
                     "\"I need a contraception method that does not require a daily pill.\"",
                     "\"I have pain with sex and I would like a pelvic floor physical therapy referral.\"",
                     "\"Before I answer that, is this visit confidential?\"",
                 ]},
             ]},
            {"h2": "Cost and confidentiality",
             "paras": [
                 "In insurance systems, sexual health visits are often covered with no cost sharing, "
                 "and clinics frequently do not bill through the parent's policy when asked to keep a "
                 "visit confidential. Ask before the appointment, not during it.",
                 "If cost is the barrier, ask for the sliding scale directly. It exists at most "
                 "publicly funded clinics and is rarely advertised, because advertising it would "
                 "increase demand beyond capacity.",
             ]},
        ],
        "related": ["sti-testing", "disability-and-sexuality", "community-prevention"],
    },
    {
        "slug": "mental-health-and-desire",
        "title": "When Desire Disappears: Mental Health, Medication, and Libido",
        "dek": "Low desire is a symptom far more often than it is an identity. The differential "
               "diagnosis is short, and most of it is treatable.",
        "summary": "The medical and psychological causes of low desire, how common medications affect "
                   "it, and what to ask a prescriber instead of simply accepting the side effect.",
        "minutes": 6,
        "date": "2027-01-01",
        "lead": "Desire is one of the first things to go when something else is wrong, which makes it a "
                "useful early warning and a terrible thing to blame yourself for.",
        "key_points": [
            "Depression, anxiety, sleep apnea, thyroid disease, anemia, and chronic pain all reduce "
            "desire.",
            "SSRIs commonly delay orgasm and reduce desire; alternatives and add-on strategies exist.",
            "Alcohol, cannabis, and opioids all suppress desire with regular use.",
            "A lifelong pattern with no distress is an orientation, not a disorder.",
        ],
        "sections": [
            {"h2": "The short differential",
             "blocks": [
                 {"list": [
                     "Sleep: fewer than six hours a night reliably reduces desire in both sexes.",
                     "Depression and anxiety, which reduce desire directly and through medication.",
                     "Thyroid and iron, both cheap to test and both commonly missed.",
                     "Hormonal contraception, which affects desire for a minority and is worth "
                     "switching to test.",
                     "Relationship context, which is a cause and not an excuse.",
                 ]},
             ]},
            {"h2": "Talking to a prescriber",
             "paras": [
                 "Sexual side effects are among the most common reasons people stop antidepressants, "
                 "and among the least often discussed. The conversation is one sentence: \"This is "
                 "working for my mood but it has changed my sex life, and I want to talk about options.\"",
                 "Options include dose adjustment, switching within class, adding bupropion where "
                 "appropriate, and non-drug treatment for the underlying condition. None of that "
                 "requires accepting a permanent trade.",
             ]},
            {"h2": "The rule worth keeping",
             "paras": [
                 "A change in desire is a symptom. A stable pattern is a configuration. Treating the "
                 "first as the second, or the second as a disease, are the two mistakes that cause "
                 "the most distress.",
             ]},
        ],
        "related": ["gender-and-desire", "desire-discrepancy", "menopause"],
    },
    {
        "slug": "digital-privacy",
        "title": "Digital Privacy for Sexual Health",
        "dek": "Search history, period apps, location data, and dating profiles are all discoverable. "
               "The defaults are not on your side.",
        "summary": "Practical privacy hygiene for sexual health: what apps collect, how to reduce "
                   "exposure, and what to do if something leaks.",
        "minutes": 5,
        "date": "2027-01-01",
        "lead": "Health data is among the most sensitive data a person generates, and the apps that "
                "collect it are usually free, which means the business model requires using it. "
                "Thinking about this once, deliberately, prevents most of the harm.",
        "key_points": [
            "Period and fertility apps frequently share data with advertisers; check the privacy "
            "settings and the jurisdiction.",
            "Incognito mode hides history from your device, not from your network or your employer.",
            "Dating profiles are public data; assume anything in a photo can be reverse searched.",
            "Two-factor authentication on the email account that receives clinic mail is the single "
            "highest-value step.",
        ],
        "sections": [
            {"h2": "What to do this week",
             "blocks": [
                 {"list": [
                     "Turn on two-factor authentication for the email account your clinic uses.",
                     "Check whether your health app allows a passcode lock independent of the phone.",
                     "Remove location metadata from photos before sharing; most phones do this by "
                     "default now, verify it.",
                     "Use a separate email for dating and health services, so a search does not link "
                     "them.",
                     "Read the section of a period app's privacy policy that names third parties. If "
                     "it is vague, assume sharing.",
                 ]},
             ]},
            {"h2": "What not to worry about",
             "paras": [
                 "Teleheath visits are covered by the same confidentiality rules as in-person care in "
                 "most jurisdictions, and clinic records are protected more strongly than consumer app "
                 "data.",
                 "The realistic threat model is not a hacker targeting you. It is an advertiser, a "
                 "family member with access to a shared device, or an employer monitoring a work "
                 "machine.",
             ]},
        ],
        "related": ["healthcare-navigation", "porn-literacy", "consent-culture-law"],
    },
    {
        "slug": "consent-culture-law",
        "title": "Consent, Law, and Culture",
        "dek": "Legal definitions lag ethical ones, and they vary enormously. Knowing the difference "
               "protects you and the people around you.",
        "summary": "How consent is defined in law across jurisdictions, where affirmative-consent "
                   "standards apply, and why ethical practice exceeds legal minimums.",
        "minutes": 6,
        "date": "2027-01-01",
        "lead": "The law on consent is a floor, not a standard of behavior. In many places it is a low "
                "floor, and in all places it is slower than the culture around it.",
        "key_points": [
            "Legal standards range from force-based definitions to affirmative consent requirements.",
            "Age of consent varies by jurisdiction and by the relationship between the parties.",
            "Intoxication affects legal capacity in most systems; the exact threshold varies.",
            "Legality is not the same as ethics, and meeting the legal minimum is not a defense "
            "worth building a life on.",
        ],
        "sections": [
            {"h2": "Three legal models",
             "blocks": [
                 {"list": [
                     "Force-based: the prosecution must show force or threat. Still the standard in "
                     "some jurisdictions and the weakest protection for victims.",
                     "Lack of consent: consent must be present; the question is whether it was given, "
                     "not whether force was used.",
                     "Affirmative consent: consent must be affirmative, conscious, and voluntary, and "
                     "silence or passivity is not consent. Adopted in some jurisdictions and on many "
                     "campuses.",
                 ]},
             ]},
            {"h2": "Where culture is ahead",
             "paras": [
                 "Ethical practice already exceeds every legal model here: continuous consent, "
                 "attention to freezing, checking in, and treating a previous yes as non-transferable. "
                 "None of that is legally required anywhere, and all of it is what actually prevents "
                 "harm.",
                 "This is the argument for teaching consent as a skill rather than as a warning. The "
                 "warning teaches people what not to be caught doing. The skill teaches them how to "
                 "behave.",
             ]},
            {"h2": "Practical notes",
             "paras": [
                 "Age of consent commonly ranges from 14 to 18, frequently with close-in-age exemptions "
                 "and separate rules for positions of authority. It is worth knowing your own "
                 "jurisdiction rather than assuming.",
                 "Consent given while heavily intoxicated is legally unreliable in most systems. If you "
                 "are unsure whether someone can consent, the answer is not to proceed carefully, it "
                 "is not to proceed.",
             ]},
        ],
        "related": ["consent-as-practice", "sex-ed-for-parents", "community-prevention"],
    },
    {
        "slug": "community-prevention",
        "title": "Public Health: Testing, Vaccines, and Why Herd Effects Matter",
        "dek": "Sexual health outcomes are driven more by access and stigma than by individual "
               "discipline. That is good news, because access and stigma are changeable.",
        "summary": "How public health reduces sexual harm at population scale, what individuals get "
                   "from community-level measures, and where to plug in locally.",
        "minutes": 5,
        "date": "2027-01-01",
        "lead": "Populations with easy testing, cheap treatment, and low stigma have better sexual "
                "health than populations with stricter rules and worse access. That comparison has "
                "been run many times, in many countries, with the same result.",
        "key_points": [
            "Free or cheap testing and treatment reduces population transmission more than education "
            "campaigns alone.",
            "HPV and hepatitis B vaccination prevent cancer at population scale.",
            "Stigma suppresses testing, which lengthens infectious periods and increases transmission.",
            "Individual prevention works better when the surrounding system makes it easy.",
        ],
        "sections": [
            {"h2": "What actually moved the numbers",
             "paras": [
                 "Condom distribution, rapid testing, partner notification, and treatment access are "
                 "the interventions with the clearest population-level evidence. None of them are "
                 "glamorous and each of them works.",
                 "Vaccination is the cleanest example: HPV vaccination has produced documented declines "
                 "in cervical pre-cancer in vaccinated cohorts, which is prevention measured in "
                 "decades rather than in behavior.",
             ]},
            {"h2": "The stigma mechanism",
             "paras": [
                 "Stigma does not prevent infection. It prevents testing, which means people stay "
                 "infectious longer and transmit more. Every study that measures both finds the same "
                 "direction.",
                 "That makes non-judgmental care a transmission-reduction strategy rather than merely "
                 "a kindness.",
             ]},
            {"h2": "What an individual can do",
             "blocks": [
                 {"list": [
                     "Test on a schedule rather than when worried, and say so out loud to friends; "
                     "normalizing it is the highest-leverage social act available.",
                     "Vaccinate for HPV and hepatitis B if you have not.",
                     "Buy condoms in quantity and give them away without commentary.",
                     "Support clinics that serve people who cannot pay, because that is where "
                     "transmission actually gets interrupted.",
                 ]},
             ]},
        ],
        "related": ["sti-testing", "hpv-and-vaccines", "consent-culture-law"],
    },
]

CHANNEL["articles"] = ARTICLES
