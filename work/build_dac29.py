import json, subprocess
subprocess.run(["python3", "gen_dac29.py"], check=True)
core = json.load(open("dac29_core.json"))
sc, beats = core["scenes"], core["beats"]
W = 2.6

# innehållsmått
t, last, gap, fs, under6 = 0.0, 0.0, 0.0, 0, 0
for s in sc:
    v = s["visual"]; n = len(s["say"].split()); d = max(n / W + 0.45, 2.0)
    if n < 6: under6 += 1
    if v["type"] in ("real", "label", "board", "daycard") or v.get("note_card"):
        fs += 1; gap = max(gap, t - last); last = t
    t += d
gap = max(gap, t - last)
words = sum(len(s["say"].split()) for s in sc)
innehall = {"snittord_per_say": round(words / len(sc), 1), "say_under_6_ord": under6,
            "say_under_6_ord_kommentar": "bara nivåkortens repliker ('Level four. The yard.') – under 1 per minut",
            "faktaskyltar": fs, "verkliga_regelkort_real": sum(s["visual"]["type"] == "real" for s in sc),
            "storsta_lucka_s": round(gap, 1),
            "kommentar": f"Beräknat med granskning.py:s tempo (2,6 ord/s + 0,45 s). Faktaskylt = real/label/board/daycard eller note_card. Längd ≈{t/60:.1f} min, {words} ord, {len(sc)} scener."}

SRC = [
    {"title": "FTC – Vehicle Repossession (default, no notice, breach of the peace, deficiency example, credit report)", "url": "https://www.consumer.ftc.gov/articles/vehicle-repossession"},
    {"title": "CFPB – What happens if my car is repossessed? (no warning or court order, public/private sale notice, 7 years on credit reports)", "url": "https://www.consumerfinance.gov/ask-cfpb/what-happens-if-my-car-is-repossessed-en-865/"},
    {"title": "Cal. Civil Code 2983.2 (15/20 days' notice, delivery, within 60 days, redeem, reinstate, +10 days, warning, surplus 45 days)", "url": "https://codes.findlaw.com/ca/civil-code/civ-sect-2983-2/"},
    {"title": "Cal. Bus. & Prof. Code 7507.9 (inventory 48/72/96 hours, 60 days storage, itemized charges, plates max 60 days)", "url": "https://california.public.law/codes/ca_bus_and_prof_code_section_7507.9"},
    {"title": "Cal. Bus. & Prof. Code 7507.10 (notice of seizure, disclosure of storage charges)", "url": "https://codes.findlaw.com/ca/business-and-professions-code/bpc-sect-7507-10/"},
    {"title": "Nolo – Notices you'll get in a California car repossession (reinstate once per 12 months, twice max)", "url": "https://www.nolo.com/legal-encyclopedia/notices-you-ll-get-in-a-california-car-repossession.html"},
    {"title": "L.A. County DCBA – Vehicle Repossessions (itemized statement: 1 year to ask, 45 days to send)", "url": "https://dcba.lacounty.gov/portfolio/vehicle-repossessions/"},
]

chapters = [s["chapter"] for s in sc if s.get("chapter")]

m = {
    "channel": "Day After Court",
    "title": "Your Life at Every Level of Getting Your Car Repossessed",
    "standard": "DAC_STANDARD",
    "format": "FORMAT_BLUEPRINT – DAC (Your Life at Every Level of …, nivåkort, siffror på föremål) + DUI-mallen (vanlig händelse i tidsordning)",
    "style": "qm", "look": "dac_semireal", "voice": "am_michael", "speed": 0.97, "lang": "en-us",
    "music": "calm", "music_level": 0.06,
    "beats": beats, "scenes": sc,
    "seo": {
        "title": "Your Life at Every Level of Getting Your Car Repossessed",
        "title_b": "Your Car Got Repossessed at 3:12 AM. Every Level After",
        "sokfras": "your life at every level of",
        "sokfras_kalla": "YouTubes sökförslag 29/11 i TREND_2026-11-29 ('your life at every level of' → attractiveness, wealth, net worth …). Egna sökförslag för 'what happens if your car gets repossessed' kunde inte hämtas i körningen (WebFetch mot suggestqueries nekades: permission ej besvarad) – render-körningen kontrollerar frasen i Chrome.",
        "hook": "It's 3:12 AM and a tow truck is lifting your car out of spot 14. This is every level of a California car repossession, from the empty spot to the postmark that decides whether you owe $6,050.",
        "summary": "Your car is repossessed at 3:12 in the morning, two payments behind. This video follows a made-up home care aide in California through every level of getting your car repossessed, in time order: why a lender can take a car as soon as you default and without a court order (FTC, CFPB), what 'breach of the peace' means, the inventory of your personal effects within 48 hours (72 or 96 with weekends and holidays) and the 60-day storage rule (Bus. & Prof. Code 7507.9), itemized storage charges and the 60-day cap on plate storage, the Notice of Intent to Dispose with at least 15 days' notice (20 outside California), the right to redeem, the conditional right to reinstate and the 10-day extension on written request (Civil Code 2983.2), the public auction, the 45-day surplus rule, what a deficiency is, the itemized statement, the deficiency lawsuit, the 60-day notice rule that ties the deficiency to the date the notice was given, and why a repossession can stay on a credit report for up to seven years.\n\nEveryone in this story is made up, and so are the lender, the repossession company, the dollar amounts ($486, $11,460, $1,944, $5,900, $490, $6,050), the dates and the outcome of the case. The rules come from the sources listed below. Real cases depend on the contract, the facts and the state.",
        "disclaimer": "This video explains general U.S. and California consumer rules about vehicle repossession for education and entertainment. It is not legal advice, and nothing in it tells you what to do in your own case. Laws differ by state and change over time. If your car is repossessed, read every notice you receive, check the official sources, and talk to a licensed attorney, a legal aid office or your court's self-help center.",
        "keywords": ["your life at every level of", "your life at every level", "car repossession", "car repossessed", "what happens if your car gets repossessed", "repo", "repossession california", "notice of intent to dispose", "deficiency balance", "reinstate car loan", "repossession personal property", "repossession credit report 7 years"],
        "sources": SRC,
        "question": "Do you know where your car is right now, and how many days behind it would take to lose it?",
        "pinned_comment": "Honest question: if your car disappeared at 3 AM tonight, would your first call be the police or the lender?",
        "hashtags": ["#carrepossession", "#lawexplained", "#california"],
        "playlist": "What Really Happens After... (Every Stage, U.S. Law Explained)",
        "chapters_note": "kapitel = 'chapter'-fälten: " + " / ".join(chapters),
    },
    "thumb": {
        "kind": "dac_semireal",
        "klickfraga": "Bilen lyfts bort av en bärgare klockan 03:12 medan du står i strumplästen med nyckeln – vad händer på varje nivå efter det, och kan du någonsin få tillbaka den?",
        "hot_i_bild": "Bärgningsbilen med den silverfärgade bilen på lyftet, jättestor i vänster halva under gula varningsljus; den tomma parkeringsrutan med målad '14' i förgrunden; hjälten stor i höger tredjedel (≈60 % av höjden) i pyjamas, chockad, med nyckeln i handen.",
        "hjalte_andel": 60, "textord": 3,
        "skiljer_sig": "Förra DAC (dac-27, IRS): inomhus i varmt kök, ett papper som hot, text '30 DAYS'. dac-26 (Mexiko): dagsljus, rondell, '48 HOURS'. Nu: natt-exteriör med starkt gult ljus från bärgaren (ljus mot mörk bakgrund, inte helt mörk – gatlykta + ljuskägla), ett FORDON som hot och en klocktid '3:12 AM' i stället för belopp eller frist.",
        "jamfor_ark": "chk/jamfor-dac-2026-11-29.png",
        "jamfor_mot": ["DqyGPrK3LGQ (Baldy POV, Every Pilot Rank)", "Your Life at Every Level of Living Off the Grid (Honest Life POV, 678 751 – Action 23/11)", "TpfCu6sXmLA (vår Mexiko-video)"],
        "forsta_scen_matchar": "Scen 1 (0–6 s) är miniatyr A i rörelse: samma parkering (apt_lot_night), bärgaren lyfter den silverfärgade bilen ur ruta 14, hjälten i pyjamas springer fram med nyckeln, skylten SPOT 14.",
        "soktest": "D0 från TREND_2026-11-29 + WebSearch 29/11: ingen video med titeln 'Your Life at Every Level of Getting Your Car Repossessed' hittades; träffarna om repossession är nyhetsklipp (dailydot, motor1) och rådgivningsartiklar, inga 'Every Level'-videor. YouTube-topplistan kunde inte läsas från molnet – render-körningen gör om D0/C3 i Chrome.",
        "variants": [
            {"id": "A", "layout": "bärgaren med bilen jättestor till vänster, tom ruta '14' i förgrunden, hjälten stor i höger tredjedel, text uppe till vänster", "text": "LEVEL 1", "label": "3:12 AM (gul undertitel)", "scene": "parkering vid flerfamiljshus på natten, gatlykta + bärgarens gula ljus gör bilden ljus nog (inte helt mörk), hjälten i pyjamas och strumpor, chockad; inga logotyper"},
            {"id": "B", "layout": "ANNAN bild: jättestort vitt kuvert med lila poststämpel 'MAY 6' i förgrunden, hjälten liten och pekar på en väggkalender", "text": "64 DAYS", "label": "4 DAYS LATE (gul)", "scene": "dagsljust kök, väggkalender med röda kryss"},
            {"id": "C", "layout": "ANNAN bild: bilen bakom ett kedjestängsel i en depå, hjälten med handen på staketet", "text": "$6,050?", "label": None, "scene": "bärgningsdepå i eftermiddagssol vid motorvägen (DAC får ha fråga)"},
        ],
        "gemini_prompt_A": "Create an image, 16:9 landscape, clean semi-realistic illustration, thin dark outlines, muted realistic colors. Apartment parking lot at night, warm streetlight and bright amber flashing lights from a tow truck lighting the scene. A tow truck lifting a silver sedan fills the left half, large. A painted parking space number '14' on the asphalt in the foreground. The main character, a man in a gray hoodie over pajama pants and socks, is in the right third, large (head and upper body at least 55% of frame height), shocked, holding a car key, looking at the tow truck. Strong light on the character, darker background. Empty space top left for text. No text, no logos, no brand names, no real people.",
    },
    "forbattring": {
        "forra_videon": "Senaste DAC: TpfCu6sXmLA 'Your Life at Every Level of a Rental Car Crash in Mexico' (29/11 00:30, Public ej bekräftad, inga Studio-siffror än). Före: K2lPH0w1HYk (självkassan) 1 exponering vid 2 h; b1w06aHERrc 3 exp på 14 h (KLICK_2026-11-25/26). DAC 28 d (TITTARTID_ANALYS 23/11): 663 exp, 3,8 % CTR, 4:37 snitt. Inga nyare Studio-siffror finns i projektet.",
        "problem": "De senaste DAC-ämnena (gripande, Mexiko, IRS) är antingen smala eller abstrakta i första bilden (ett papper); exponeringarna är nästan noll, och DUI-mallens styrka – en vardaglig händelse som syns i bild från bildruta 0 – har inte använts sedan krocken 21/11.",
        "andring": "En händelse som miljontals bilägare fruktar och som SYNS från bildruta 0 (bärgaren lyfter bilen 03:12), i DUI-mallens tidsordning dag 0 → dag 64 → auktionen → stämningen. Två klockor som tittaren räknar med (15+10 dagar för att få tillbaka bilen, 60 dagar för varslet) och en gåta – poststämpeln – som planteras 0:16 och löses av kalendern från första minuten. Pyjamas-scenen ersätter papperet som krok.",
        "forvantat": "CTR ≥ 4 % (fordon + klocktid i miniatyren, trendtitel), ≥ 55 % kvar vid 0:30, ≥ 35 % vid 2:00, snittvisning ≥ 5:00.",
        "referens": "Honest Life POV 'Your Life at Every Level of Living Off the Grid' (678 751 visningar, månad, Action 23/11 i TREND_2026-11-29) + Baldy POV DqyGPrK3LGQ + vår DUI-video nQH7-SvcInA (3,8 % CTR, 5:49). Transkript kunde inte hämtas: ingen Chrome i molnkörningen (youtube-transcriber kräver den), tubealfred/vidIQ användes inte (inga krediter kontrollerade). Kroken 0/5/10/20/30 s enligt DAC_STANDARD 2 och FORMAT_BLUEPRINT DAC: 0 s händelsen + insats i du-form (03:12, plats 14, $972), ~6 s bilen försvinner, ~11 s grannen reagerar ('Spot fourteen's empty'), ~16 s löftet, ~21 s gåtan (poststämpeln, $6 050), ~26 s väskan och bilbarnstolen, ~32 s kalendern (motivet).",
        "vi_slår_den_med": "Verkliga klockor som tittaren kan använda samma dag (48/72/96 timmar för listan, 60 dagars förvaring, 15/20 dagars varsel, +10 dagar skriftligen, 45 dagar för överskott och specifikation, 1 år, 7 år) med paragraf på skärmen var ≤30:e s, plus ett slut där en detalj från första minuten (kalendern som börjar på noll) avgör $6 050.",
        "trend": {
            "fras": "your life at every level of",
            "kalla": "TREND_2026-11-29 (sökförslag 29/11 'your life at every level of' → wealth, net worth, homeless …; Action-siffror 23/11) + WebSearch 29/11.",
            "trendvideo": "Your Life at Every Level of Living Off the Grid – Honest Life POV – 678 751 (månad); Your Life at Every Level of Financing a $71,850 Backyard Pool – Mr.Beanie – 17 021 (vecka) (pengar/bil-skuld i 'Every Level'-mallen)",
            "andrat": "'Your Life at Every Level of …' på ett skuldämne som QM:s publik också söker (bilskuld – jfr QM:s $68K-trucks MjRogpkdeOA och TREND 29/11 '$100 000 trucks on average salaries'). Titeln 'Your Life at Every Level of a 3:12 AM Car Repossession' valdes bort: titellikhet 0,71 mot dac-26 (originalitet.py max 0,70).",
        },
    },
    "experiment": {"variable": "händelse som syns i bildruta 0 (fordon bärgas) i stället för ett papper/kort", "metric": "CTR, 0:30-andel, snittvisning", "decide_at": "48 h + jämförelse mot TpfCu6sXmLA och dac-27"},
    "hooks_kandidater": {
        "A_vald": "It's 3:12 in the morning, and a tow truck is lifting your car out of spot 14. (stakes + countdown; miniatyrens scen från bildruta 0; klocktid + plats inom 3 s)",
        "B": "Your car payment is 486 dollars, and you've missed two. Tonight, someone comes for it. (stakes – men inget att se förrän bärgaren kommer; används som scen 17)",
        "C": "In many states, your lender can take your car the day you default, and nobody has to call you first. (contradiction – abstrakt, blir ett kort; kommer som real-kort ~0:37)",
        "val": "A – händelsen syns från bildruta 0, belopp ($972) inom 8 s, löftet ~16 s; gåtan ~21 s; C blir första regeln ~37 s.",
    },
    "standard_check": {
        "miniatyr": "FORMAT_BLUEPRINT DAC: 'LEVEL 1' vit + gul undertitel '3:12 AM', halvrealistisk man ≈60 % höjd i höger tredjedel, 3 ord; hotet (bärgaren med bilen) störst; ljus mot mörk bakgrund; B/C andra bilder. Texten upprepar inte titeln (titeln säger 'repossessed', bilden visar tiden).",
        "krok": "du-form från första meningen; händelsen syns i bildruta 0; ingen presentation de första 12 s; löftet i klartext ~16 s; gåtan ~21 s; första verkliga regeln (FTC) ~37 s, note_card ~16 s.",
        "nivåer": "10 nivåer + slut: The empty spot, The line they can't cross, The list, The yard, The waiting, The envelope, Ten more days, The auction, The other half, The postmark, What it cost – varje nivå: första ögonblick → svårast → verklig regel → insidersanning → känsloslag.",
        "motiv": "parkeringsruta 14 och Marisols replik ('Spot fourteen's empty' → 'still empty' → 'full'), kalendern med röda kryss som börjar på noll (0:32, nivå 5, nivå 10 där gåtan löses), citrondoften (nivå 4, auktionen, slutet), klockan 03:12 (början och slutet).",
        "slut": "gåtan löst (poststämpeln 6 maj = dag 64 > 60 dagar → kravet på $6 050 hänger på varslet), men 7 år i kreditupplysningen och bilen är borta; cykeln: nya grannen Kai med ny pickup, bärgaren saktar in 03:12 och rullar vidare, lappen 'Count the days. Keep the envelope.'; fråga till tittaren.",
        "källor": f"{len(SRC)} källor i beskrivningen; källrad på varje real/label-kort.",
        "miljöer": "apt_lot_night, apt_lot_day, apartment, bus_stop, apt_door, repo_yard, car_interior, client_home, apt_mailbox, library, auction_lot, self_help_center, court_hall",
        "tittartid": "första 30 s: 6 helbildsscener på parkeringen/i köket (alla med walk_to), ingen medium/närbild, byte var ~4–6 s; första note_card ~16 s, första real-kort ~37 s.",
        "innehall": innehall,
    },
    "notes": {
        "påhittat": "alla personer (du, Marisol, brorsonen, Mr. Okafor, Benny, Courtney, auktionsutroparen, budgivaren, Dolores på självhjälpscentret, Kai), långivaren 'Mesa Auto Finance', bärgningsfirman 'Delta Line Recovery', beloppen ($486/mån, $972, $11 460, $312, $1 944, $1 120, $300, $1 420, $5 900, $490, $6 050, $3 100, 19 betalningar = $9 234), timmarna 38 → 22, datumen (3 mars, 6 maj), lot 117, 40 sekunder, att fallet avskrivs.",
        "uträkningar": "2 × $486 = $972; 4 × $486 = $1 944; $1 120 + $300 = $1 420; 15 + 10 = 25 dagar; $11 460 + $490 − $5 900 = $6 050; 19 × $486 = $9 234; 3 mars (dag 0) → 6 maj = 28 + 30 + 6 = 64 dagar (> 60 → 'four days late').",
        "osäkert": "Civil Code 2983.2 säger att köparen är ansvarig för en deficiency 'only if the notice prescribed by this section is given within 60 days of repossession' – manuset återger det och visar ett påhittat utfall (långivaren drar tillbaka stämningen); det påstås aldrig att varje försenat varsel leder dit. Om 'given' räknas från poststämpeln (utskick) är en tolkning i berättelsen – källan säger 'given', och notisen kan skickas med post. Att polisen redan har en anmälan om bärgningen sägs bara som berättelse (ingen tidsfrist anges – BSIS-guidens '1 hour' kommer från ett utkast och användes inte). Nolo-regeln 'once every 12 months, twice max' citeras från Nolo, inte direkt ur 2983.3. 'L.A. County' är en länsguide – berättelsens stad nämns inte. Specifikation 1 år / 45 dagar enligt DCBA-sidan.",
        "motor": "Nya bakgrunder (fallback inom parentes): apt_lot_night – parkering vid flerfamiljshus på natten med numrerade rutor (ruta 14 målad), gatlykta, trappa upp till lägenheterna, ljust nog (gatlykta + bärgarens gula blinkljus) – MÅSTE finnas: scen 1–6 + miniatyr A (fallback city_street natt); apt_lot_day – samma parkering i dagsljus; apt_door – lägenhetsdörr i loftgång (fallback front_door); apt_mailbox – brevlådor i entrén med lucka 14B (fallback mailroom från dac-24); repo_yard – bärgningsdepå med kedjestängsel, lucka med ringklocka, bilar i rader (fallback collector_office); car_interior (finns från dac-25, annars bank); client_home – äldre mans vardagsrum (fallback apartment); library – bibliotek med skanner (fallback self_help_center); auction_lot – bilauktion under plåttak med lotnummer på rutorna (fallback city_street); self_help_center (dac-24), court_hall, bus_stop, apartment finns. Rekvisita: tow_truck (car, lift true/false, gula blinkljus), parking_spot (text '14', empty), car (text, color), car_seat, fence, sign (text med '|'), wall_calendar (dac-27), envelope (dac-27), letter/phone/jar/scanner/mailbox/bus. hero holding: keys/phone/letter/bag; outfit pajamas (luvtröja + pyjamasbyxor + strumpor) i scen 1–12. Bifigurer: Marisol (orange, grå knut), Mr. Okafor (brun, grått hår, glasögon), Benny (navy, keps), Dolores (teal, långt hår, glasögon), budgivare (grå luvtröja), Kai (grön). sfx: engine (diesel), paper, click. 10 nivåkort som daycard. Teckenkontroll: inga pilar eller specialtecken i bildtext (pilen skrevs som 'TO'). Inga Shorts för DAC.",
        "humanizer": "humanizer:humanizer-reglerna tillämpade på alla say 29/11: inga tankstreck, inga 'Here's the thing'/'Let's dive in', inga tretal av adjektiv, inga 'not X but Y'-aforismer, konkreta detaljer i stället för abstrakta omdömen; siffror, källor och fakta oförändrade.",
        "research": "29/11: web-fetch-underagent mot sidor som WebSearch returnerade (alla HTTP 200): codes.findlaw.com (Civil Code 2983.2, gällande 1 jan 2026; B&P 7507.10), california.public.law (B&P 7507.9, verifierad 23/11 2026), consumer.ftc.gov (Vehicle Repossession, ändrad 14/7 2026), consumerfinance.gov (granskad 29/10 2026), nolo.com, dcba.lacounty.gov, bsis.ca.gov (repo_guide_draft – bara som kontroll, inte citerad). Inget belopp eller tidsgräns i en real/label-ruta kommer från annat än dessa sidor. Suggestqueries och direkta paragraf-URL:er nekades först (permission ej besvarad).",
        "spärrar": "29/11: originalitet.py GODKÄNT mot dac-21/24/25/26/27 (fraser ≤ 0,2 %, titel ≤ 0,69, upplägg ≤ 0,27, slut ≤ 0,14). granskning.py GODKÄNT utom thumb.jamfor_ark (chk/jamfor-dac-2026-11-29.png – skapas vid rendering; varning 10 nivåkort). monetisering.py GODKÄNT (varning 49 % scene). B4: största lucka mellan faktaskyltar 23,6 s, inga meningar > 25 ord, första bilden = miniatyrens scen, 6 scener första 30 s, alla wide med walk_to.",
        "publicering": "Reserv för DAC:s nästa L3 EFTER rad 86 (IRS-brevet tar 2/12 00:30 enligt kö.md). Driften sätter radnummer och lucka (KÖ_ÄNDRING_2026-11-29_DAC.md).",
        "render_kontroll": "(a) Mätrad-mallen (TITTARTID_REGLER SATSNINGSTILLÄGG p. 2) ifylld i PUBLICERAT före uppladdning, ljushet i /255; (b) gäller LS/STE – för DAC mäts ljushet och hjälte ändå: nattscenerna apt_lot_night (scen 1–6, 87–88) provmäts 3 s före hel rendering, mål ≥ 110/255 (gatlykta + bärgarljus), annars höj ljuset; (c) teckenkontroll 7.8 före rendering – manuset är skrivet utan pilar/≤/≥, antal ersatta i Mätraden; (d) gäller QM; (e) disclaimern finns kvar i den uppladdade beskrivningen (meta.json kapar vid 4 900 tecken); (f) inga Shorts för DAC; (g) SATSNING-raden; (h) p. 6: inget fält tomt i Mätraden ('ej mätt: skäl'), all text i seo.*/headline på engelska (gjort i manuset), jamfor.py på riktigt mot jamfor_mot → chk/jamfor-dac-2026-11-29.png, D0/C3 mot riktiga sökningen; kör originalitet.py + monetisering.py igen mot dac-20/21/24/25/26/27 i full form.",
    },
}
json.dump(m, open("manus/dac-2026-11-29.json", "w"), ensure_ascii=False, indent=1)
print("words", sum(len(s["say"].split()) for s in sc), innehall)
