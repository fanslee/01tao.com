# -*- coding: utf-8 -*-
"""Book 1 — extra guide: food, sleep, rest, daily habits and supplements."""

import viz

ARTICLE = {
    "slug": "foundation",
    "title": "Food, Sleep, Rest: The Foundation Under Everything",
    "dek": "No supplement improves sex more than eight hours of sleep, and nothing flattens desire "
           "faster than a bottle of wine at eleven at night and a 6 a.m. alarm.",
    "summary": "The order of leverage among sleep, alcohol, stress, food and supplements, what the "
               "evidence actually supports, and a daily template you can keep without a coach.",
    "minutes": 11,
    "date": "2027-01-01",
    "lead": "Sexual function is a vascular, hormonal, and neurological event, which means it runs on "
            "the same fuel as everything else your body does. The order of leverage is unglamorous: "
            "sleep first, alcohol second, chronic stress third, the overall food pattern fourth, and "
            "supplements last, usually not at all. Get the first three right and most people notice a "
            "difference inside a month, with no pill involved.",
    "key_points": [
        "Seven to nine hours of sleep, at a consistent wake time, outperforms every aphrodisiac on "
        "the market.",
        "Alcohol raises the expectation of sex and lowers the physiological response to it. That gap "
        "is the whole story.",
        "The food evidence is about patterns and deficiencies, not about single ingredients.",
        "Chronic stress suppresses desire through the same nervous system that breath work and rest "
        "can switch back.",
    ],
    "sections": [
        {"h2": "The order of leverage",
         "paras": [
             "Almost everyone asking about diet and sex is asking about the wrong end of the list. "
             "This is the ranking by size of effect, based on what interventions actually change "
             "measures of desire, arousal, and orgasm.",
         ],
         "blocks": [
             {"list": [
                 "Sleep duration and regularity. Largest effect, fastest change, free.",
                 "Alcohol and nicotine. Largest negative effect, and the one people most often "
                 "misread as social lubricant.",
                 "Chronic stress and recovery. Medium effect, slow to change, and the reason a "
                 "holiday often feels more sexual than a supplement stack.",
                 "The overall food pattern, meaning vegetables, fish, legumes, olive oil, and "
                 "limited ultra-processed food. Real but modest, over months.",
                 "Correcting a specific deficiency, such as iron or vitamin D. Large effect if you "
                 "have one, no effect if you do not.",
                 "Everything sold as an aphrodisiac. Usually nothing, occasionally a stimulant "
                 "wearing a costume.",
             ]},
             {"svg": viz.leverage_scale(),
              "caption": "The same ranking, drawn. Bar length is the relative size of the effect, "
                         "the axis is zero: sleep lifts most, alcohol in quantity lowers most, and "
                         "supplements do nothing in a body that is not deficient."},
         ]},
        {"h2": "Sleep, the largest single variable",
         "paras": [
             "One week of five-hour nights drops testosterone by ten to fifteen percent in young "
             "men, and the effect on women's desire, lubrication, and orgasm is reported just as "
             "clearly even though it is measured less often. Sleep is also when the parasympathetic "
             "system does its repair work, and orgasm is a parasympathetic event.",
             "Practical version: a fixed wake time seven days a week matters more than a fixed "
             "bedtime. Morning daylight within an hour of waking, ten minutes outdoors or at a "
             "bright window, anchors the rhythm. Caffeine has a six-hour half-life, so the last cup "
             "belongs eight to ten hours before bed. A cool, dark room. Screens an hour before, or at "
             "least brightness down and notifications off.",
             "Timing of sex interacts with all of this. Morning sex happens when testosterone is at "
             "its daily peak and the body is warm from sleep; evening sex happens when the "
             "parasympathetic system is available, which is better for orgasm but worse for anyone "
             "who is already depleted. The honest rule is not a time of day, it is a state: not "
             "within three hours of a large meal, not on a night of six hours or less, and not as "
             "the last item on a twenty-item to-do list.",
         ]},
        {"h2": "Alcohol, nicotine, and the rest",
         "paras": [
             "Alcohol is the most misunderstood variable in this library. Controlled studies show "
             "that it increases the expectation of arousal while decreasing the physiological "
             "response: less lubrication, less engorgement, harder to reach orgasm, and, past two "
             "drinks, markedly less reliable erection. The gap between what people expect and what "
             "their bodies do is precisely how a drink becomes a habit that quietly degrades sex.",
             "One or two drinks, early in the evening, with food, is a different proposition from "
             "four drinks at midnight. Nicotine constricts blood vessels, which is the same "
             "mechanism that causes erectile dysfunction; it also reduces genital blood flow in "
             "women. Cannabis is genuinely mixed, some people report easier orgasm, others report "
             "difficulty concentrating on sensation, and regular high-dose use is associated with "
             "lower desire in both directions. None of it is a foundation. All of it is a variable.",
             "Prescription drugs deserve their own line: SSRIs flatten desire and delay orgasm in a "
             "large fraction of users, and hormonal contraception changes desire for some women. "
             "These are medical conversations with a clinician who can adjust doses or switch "
             "molecules. Stopping a medication on your own is a worse idea than the side effect.",
         ]},
        {"h2": "Food: the pattern, not the ingredient",
         "paras": [
             "Genital arousal is a blood-flow event, so the diet that protects blood vessels protects "
             "sex. The pattern with the most evidence is the Mediterranean one: vegetables and fruit "
             "at most meals, olive oil as the main fat, fish twice a week, nuts and legumes, whole "
             "grains, modest dairy, and limited ultra-processed food and added sugar.",
             "Two specific notes. First, ultra-processed food and sugar-sweetened drinks are "
             "associated with erectile dysfunction and lower testosterone in large cohorts, which is "
             "an association worth taking seriously and not a reason to moralise about a biscuit. "
             "Second, several vitamins and minerals matter mainly when you are short of them.",
         ],
         "blocks": [
             {"table": {
                 "head": ["Nutrient", "Where it comes from", "What it actually does"],
                 "rows": [
                     ["Iron", "Red meat, lentils, chickpeas, spinach, fortified cereal",
                      "Deficiency causes fatigue and breathlessness, which read as low desire. Common "
                      "in menstruating women; get ferritin tested before supplementing"],
                     ["Vitamin B12", "Fish, meat, eggs, dairy, fortified foods",
                      "Deficiency causes fatigue, numbness, low mood. Higher risk on a vegan diet"],
                     ["Vitamin D", "Sunlight, oily fish, fortified foods",
                      "Low levels associate with low mood and lower testosterone; correcting a real "
                      "deficiency helps, mega-dosing does not"],
                     ["Omega-3", "Oily fish twice a week, walnuts, flaxseed",
                      "Supports endothelial function, which is the mechanism behind arousal"],
                     ["Zinc", "Meat, shellfish, seeds, legumes",
                      "Needed for testosterone production, but supplementing beyond sufficiency "
                      "does not raise it"],
                     ["Magnesium", "Nuts, seeds, greens, whole grains",
                      "Sleep quality and muscle relaxation; deficiency is common in poor sleepers"],
                 ]}},
             {"note": "Oysters, chocolate, celery and champagne have folklore rather than evidence. "
                      "Where a mechanism exists it is zinc, arginine, or anticipation, and none of "
                      "them outperform a week of good sleep."},
         ]},
        {"h2": "Hydration, and the bladder as an organ of sex",
         "paras": [
             "Mild dehydration produces headaches, fatigue, and reduced mucosal moisture, which "
             "people experience as vaginal dryness or as friction that arrives too early. Water "
             "through the day, not a litre at bedtime. Urinating after sex reduces the risk of "
             "urinary tract infection, and so does drinking enough that you actually need to.",
             "What not to do: cut fluids in the afternoon to avoid interruptions. A bladder that is "
             "chronically irritated by concentrate is a bladder that interrupts sex anyway.",
         ]},
        {"h2": "Eating habits across the day",
         "paras": [
             "Meal timing changes the state you arrive in. A protein-containing breakfast and a "
             "moderate lunch keep blood sugar stable, which keeps energy and mood stable through the "
             "afternoon. A very large meal within two to three hours of sex sends blood to the gut "
             "and makes the body sluggish, which is physiology rather than reluctance.",
             "Skipping food before a date and drinking on an empty stomach is the most common "
             "self-inflicted problem in this list: the alcohol hits twice as hard, and the resulting "
             "encounter is one the body was never going to enjoy. Caffeine is useful in the morning "
             "and a liability after mid-afternoon for anyone whose arousal arrives with a racing "
             "heart they then read as anxiety.",
         ],
         "blocks": [
             {"list": [
                 "Eat something with protein and fat before drinking, always.",
                 "Keep the last big meal two to three hours before sex.",
                 "Caffeine before noon if your sleep is fragile; never after 2 p.m.",
                 "One or two glasses of water per alcoholic drink, and a glass before bed.",
                 "Do not use energy drinks as a substitute for sleep. They borrow arousal and charge "
                 "interest.",
             ]},
         ]},
        {"h2": "Rest, stress, and the nervous system",
         "paras": [
             "Chronic stress keeps the sympathetic system on, and desire is one of the first things "
             "the body drops when it believes it is under threat. Cortisol is not the villain of the "
             "story, but a cortisol curve that never comes down is incompatible with arousal, let "
             "alone orgasm.",
             "What measurably helps: ten minutes a day of slow breathing or a body scan, two hours a "
             "week outdoors, which is the dose associated with better mood in large studies, one "
             "full day a week that is not a work day in disguise, and sleep that is protected as if "
             "it were a meeting with someone important. Overtraining does the same damage as "
             "undertsleeping: if resting heart rate is up and desire is down, the training load is "
             "the first suspect.",
         ]},
        {"h2": "A daily template that survives real life",
         "paras": [
             "The point of a template is to remove decisions, not to be followed perfectly.",
         ],
         "blocks": [
             {"svg": viz.day_clock(),
              "caption": "One day, plotted. The lavender band is the night, 23:00 to 07:00; the "
                         "hatched block is the three hours before bed, where alcohol costs the "
                         "most, because it wrecks the second half of the night that does the "
                         "repair work."},
             {"table": {
                 "head": ["When", "What", "Why it is there"],
                 "rows": [
                     ["Within an hour of waking", "Ten minutes of daylight, water, protein breakfast",
                      "Anchors the sleep rhythm and blood sugar for the whole day"],
                     ["Mid-morning", "Ten-minute walk", "Cheapest blood-flow and mood intervention "
                      "available"],
                     ["Early afternoon", "Last caffeine", "Protects the sleep that carries most of "
                      "the effect"],
                     ["Late afternoon", "Strength twice a week, cardio three times a week, or the "
                      "ten-minute sequence", "Movement, in whatever form the day allows"],
                     ["Evening", "Lights down, screens off an hour before bed, no alcohol within "
                      "three hours of sleep", "Protects sleep architecture, and therefore desire"],
                     ["Weekly", "Two hours outdoors, one full rest day", "Recovery is a sex "
                      "intervention, not a break from one"],
                 ]}},
         ]},
        {"h2": "Supplements: the short list and the long skip",
         "paras": [
             "Correct a deficiency, do not chase a feeling. Iron and B12 only with a blood test that "
             "says you need them; vitamin D in winter or if you are indoors all day, at a normal "
             "dose rather than a heroic one. Beyond that the evidence thins quickly: maca has small "
             "trials with inconsistent results, ashwagandha has small positive studies and a liver "
             "safety signal, and \"testosterone boosters\" do not raise testosterone in people who "
             "are not deficient.",
             "The expensive version of this advice is a drawer full of bottles. The cheap version is "
             "a bedtime, a walk, and a blood test once a year.",
         ]},
        {"h2": "What the foundation cannot fix",
         "paras": [
             "Sleep, food and rest improve the physical layer of sex. They do not fix pain with "
             "penetration, trauma responses, a relationship where nobody asks, or a medication that "
             "has flattened orgasm. Those need a clinician, a therapist, or a conversation, and no "
             "amount of olive oil substitutes for any of them.",
         ]},
    ],
    "clinical": [
        "Fatigue that does not improve with sleep, or breathlessness on stairs",
        "Periods that are very heavy, or hair loss and always feeling cold, which point at thyroid "
        "or iron problems",
        "Desire that disappears alongside low mood, or alongside a new medication",
        "Pain with sex, or dryness that persists despite arousal and lubricant",
        "Erectile difficulties that arrive suddenly, which can be an early vascular signal",
    ],
    "faq": [
        {"q": "Is there a food that increases desire?",
         "a": "No single food does, in any study worth citing. What changes desire is sleep, "
              "alcohol reduction, stress reduction, and correcting a deficiency such as iron or "
              "vitamin D. The rest is anticipation, which is real but not nutritional."},
        {"q": "How much does alcohol actually matter?",
         "a": "More than most people want to hear. One or two drinks early in the evening is "
              "compatible with good sex. Four drinks at midnight reliably reduces lubrication, "
              "engorgement, and the ability to reach orgasm, while increasing the expectation of a "
              "great time."},
        {"q": "Do I need eight hours?",
         "a": "Seven to nine for most adults, and regularity matters as much as duration. If you can "
              "only change one thing, fix the wake time, because it drags everything else, "
              "including bedtime, into line."},
        {"q": "Should I take a testosterone booster?",
         "a": "Not unless a blood test shows you are low, in which case the treatment is supervised "
              "and prescription. Over-the-counter boosters do not raise testosterone in people who "
              "are already in range, and some contain undisclosed hormones."},
        {"q": "Do supplements interact with anything important?",
         "a": "Yes, and the interaction that matters most here is contraceptive: St John's wort and "
              "activated charcoal reduce the effectiveness of hormonal contraception, and so do some "
              "antibiotics. Ask a pharmacist before adding anything to the stack, including herbal "
              "teas sold as calm."},
    ],
    "related": ["movement", "desire-discrepancy", "mental-health-and-desire", "arousal-anatomy"],
}
