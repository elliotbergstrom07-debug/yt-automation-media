"""Generator för dac-2026-11-29 (Day After Court – bilen hämtas 03:12, Kalifornien)."""
import json

W = 2.6


def H(x=0.3, expr="worried", arms="down", walk=None, hold=None, outfit=None):
    h = {"x": x, "expr": expr, "arms": arms}
    if walk is not None: h["walk_to"] = walk
    if hold: h["holding"] = hold
    if outfit: h["outfit"] = outfit
    return h


def F(name, x, outfit, hair, say=None, walk=None, **kw):
    f = {"x": x, "outfit": outfit, "name": name, "hair": hair}
    if walk is not None: f["walk_to"] = walk
    if say: f["say"] = say
    f.update(kw)
    return f


def sc(loc, hero, props=None, friends=None, note=None, **kw):
    v = {"type": "scene", "location": loc, "shot": "wide", "hero": hero}
    if props: v["props"] = props
    if friends: v["friends"] = friends
    if note: v["note_card"] = {"text": note}
    v.update(kw)
    return v


def real(head, big, text, source):
    return {"type": "real", "head": head, "big": big, "text": text, "source": source}


def label(big, text, source, bad=True):
    return {"type": "label", "big": big, "text": text, "source": source, "bad": bad}


def card(n, sub):
    return {"type": "daycard", "label": f"LEVEL {n}", "sub": sub}


TOW = {"type": "tow_truck", "x": 0.62, "car": "silver sedan", "lift": True}
CAL = lambda t, x=0.78: {"type": "wall_calendar", "x": x, "text": t}
S14 = {"type": "parking_spot", "x": 0.5, "text": "14", "empty": True}

FTC = "FTC, Vehicle Repossession"
CFPB = "CFPB, What happens if my car is repossessed?"
C2983 = "Cal. Civil Code 2983.2"
B9 = "Cal. Bus. & Prof. Code 7507.9"
B10 = "Cal. Bus. & Prof. Code 7507.10"
NOLO = "Nolo, Notices in a California car repossession"
LAC = "L.A. County DCBA, Vehicle Repossessions"

S = []  # (say, visual, beat_typ, beat_text, extra)


def add(say, visual, typ, text, **extra):
    S.append((say, visual, typ, text, extra))


# ---------------- KROK (0:00–0:55) ----------------
add("It's 3:12 AM. A tow truck is lifting your car out of spot 14.",
    sc("apt_lot_night", H(0.22, "shock", "reach", walk=0.3, hold="keys", outfit="pajamas"), [TOW, {"type": "sign", "x": 0.9, "text": "SPOT 14"}]),
    "hot", "03:12 – bärgaren lyfter bilen ur plats 14, 61 dagar efter", chapter="Level 1: The empty spot", sfx="engine")
add("You're only two payments behind, and you run down the stairs in socks.",
    sc("apt_lot_night", H(0.3, "shock", "reach", walk=0.46, hold="keys", outfit="pajamas"), [dict(TOW, x=0.7)]),
    "hot", "nyckeln öppnar ingenting")
add("Its amber lights swing around the corner, and your car is gone.",
    sc("apt_lot_night", H(0.36, "shock", "down", walk=0.5, outfit="pajamas"), [dict(TOW, x=0.92)]),
    "hot", "bilen är borta runt hörnet")
add("Your neighbor Marisol leans out in a robe and reads the painted number.",
    sc("apt_lot_night", H(0.34, "sad", "down", walk=0.4, outfit="pajamas"), [S14],
       [F("Marisol", 0.8, "orange", "gray_bun", say="Spot fourteen's empty.", walk=0.74)]),
    "människor", "Marisol: Spot fourteen's empty")
add("This is your life at every level of getting your car repossessed in California.",
    sc("apt_lot_night", H(0.36, "worried", "down", walk=0.44, outfit="pajamas"), [S14],
       note="FTC: IN MANY STATES, THEY CAN TAKE IT AS SOON AS YOU DEFAULT"),
    "hot", "löftet: varje nivå, Kalifornien")
add("By the end, you'll know why one cheap postmark ends up worth 6,050 dollars.",
    sc("apt_lot_night", H(0.36, "doubt", "hold", walk=0.42, hold="keys", outfit="pajamas"),
       [{"type": "envelope", "x": 0.6, "text": "POSTMARK ?|$6,050"}]),
    "gåta", "gåtan: varför är poststämpeln värd $6 050?")
add("Your work bag is still in that trunk. So is your nephew's car seat, and your first client is at 8.",
    sc("apt_lot_night", H(0.32, "worried", "point", walk=0.4, outfit="pajamas"), [S14, CAL("MAR 3", 0.86)],
       note="CFPB: NO WARNING OR COURT ORDER NEEDED IN MANY STATES"),
    "hot", "jobbväskan och bilbarnstolen är i bagaget")
add("Back upstairs, you uncap a red marker and circle today on the kitchen calendar. March 3. You write a small zero in the corner.",
    sc("apartment", H(0.36, "sad", "point", walk=0.5, outfit="pajamas"), [CAL("MAR 3|DAY 0", 0.66)]),
    "gåta", "kalendern: en nolla i hörnet")
add("Here is the first rule, and it surprises almost everyone. In many states, your lender can take the car as soon as you default.",
    real("FEDERAL TRADE COMMISSION", "AS SOON AS", "you default on your loan or lease, in many states", FTC),
    "vändning", "regel: direkt vid default")
add("Level one. The empty spot.", card("ONE", "the empty spot"), "hot", "nivåkort 1")
add("Default doesn't need a judge. The CFPB says that in many states a lender can repossess without a warning or a court order once you've missed a payment.",
    real("CONSUMER FINANCIAL PROTECTION BUREAU", "NO COURT ORDER", "repossession after a missed payment, often without warning", CFPB),
    "hot", "ingen domstol, ingen varning")
add("The FTC goes further. The lender might be able to take the car at any time, without notice, and come onto your property to do it.",
    label("ANY TIME", "without notice, even from your property", FTC),
    "hot", "när som helst, på din mark")
add("At 3:40 you call the police to report it stolen. The dispatcher types for a moment and tells you it isn't stolen. It's been reported as a repossession.",
    sc("apartment", H(0.34, "shock", "hold", hold="phone", outfit="pajamas"), [{"type": "phone", "x": 0.58, "text": "911 NON-EMERGENCY|3:40 AM"}],
       note="FTC: THEY MAY TAKE IT WITHOUT NOTICE"),
    "vändning", "polisen: inte stulen – hämtad")

# ---------------- NIVÅ 2 ----------------
add("Level two. The line they can't cross.", card("TWO", "the line they can't cross"), "hot", "nivåkort 2", chapter="Level 2: The line they can't cross")
add("There is one limit on that night. The FTC says the lender can't breach the peace when it takes the car.",
    real("FEDERAL TRADE COMMISSION", "THE PEACE", "a lender can't breach the peace during a repossession", FTC),
    "vändning", "gränsen: breach of the peace")
add("Breaching the peace means using physical force or threatening to use it. Nobody touched you. You were asleep, and the lot is open to the street.",
    sc("apt_lot_day", H(0.3, "doubt", "point", walk=0.42), [S14, {"type": "sign", "x": 0.86, "text": "RESIDENT PARKING"}],
       note="FTC: BREACH OF THE PEACE = FORCE OR THREAT OF FORCE"),
    "vändning", "ingen kraft användes – öppen parkering")
add("In the daylight you see the only evidence. Two dark marks where the tires were, and a paper clip from your work badge on the ground.",
    sc("apt_lot_day", H(0.36, "sad", "reach", walk=0.48), [S14]),
    "hot", "spåren i asfalten", silence=True)
add("You go back over the last two months in your head. Your home care agency lost a contract in January, and your hours went from 38 to 22.",
    sc("apartment", H(0.36, "sad", "hold", hold="phone"), [{"type": "phone", "x": 0.6, "text": "SHIFTS THIS WEEK|22 HRS"}],
       note="CFPB: A MISSED PAYMENT CAN BE ENOUGH"),
    "hot", "timmarna sänktes 38 → 22")
add("The car payment is 486 dollars, so two missed ones come to 972. In February you paid rent instead. In March you paid the electric bill and your nephew's school trip.",
    sc("apartment", H(0.34, "worried", "point", walk=0.44), [CAL("FEB: RENT|MAR: POWER", 0.66), {"type": "letter", "x": 0.86, "title": "AUTO LOAN", "tag": "$486 / MO"}]),
    "hot", "$486 i månaden, två missade")
add("By 7 the bus app says your route takes an hour and 14 minutes. Your client, Mr. Okafor, needs his vitals checked at 8.",
    sc("bus_stop", H(0.3, "worried", "hold", walk=0.38, hold="phone"), [{"type": "phone", "x": 0.58, "text": "ROUTE 44|1 HR 14 MIN"}],
       note="FTC: THEY CAN'T BREACH THE PEACE"),
    "hot", "bussen tar 1 h 14 min, klient kl 8")
add("Your pressure cuff is in the work bag. The work bag is somewhere in a lot you've never seen, inside a car that isn't yours anymore.",
    {"type": "closeup", "location": "bus_stop", "expr": "sad", "look": -1, "thought": "MY BAG?", "bad": True},
    "gåta", "väskan i en okänd tomt")

# ---------------- NIVÅ 3 ----------------
add("Level three. The list.", card("THREE", "the list"), "hot", "nivåkort 3", chapter="Level 3: The list")
add("On day 2, an envelope is taped to your door. It's from Delta Line Recovery, a company you've never heard of, and it's a list.",
    sc("apt_door", H(0.32, "doubt", "hold", walk=0.4, hold="letter"), [{"type": "letter", "x": 0.6, "title": "NOTICE OF SEIZURE", "tag": "PERSONAL EFFECTS"}]),
    "gåta", "listan från bärgningsfirman")
add("California puts a clock on that list. The repossession agency has to give you the inventory no later than 48 hours after it takes the car.",
    real("CALIFORNIA LAW", "48 HOURS", "to send you the inventory of what was inside", B9),
    "vändning", "regel: inventering inom 48 h")
add("If a weekend or a holiday falls in that window, the agency gets 72 hours. If both do, it gets 96.",
    label("72 / 96 HOURS", "when a weekend or a holiday falls in the window", B9, bad=False),
    "vändning", "72/96 h vid helg")
add("The list is exact. One black work bag. One pressure cuff. One child car seat, gray. Phone charger. Seven dollars in quarters.",
    sc("apartment", H(0.34, "sad", "hold", hold="letter"), [{"type": "letter", "x": 0.6, "title": "INVENTORY", "tag": "1 CAR SEAT, GRAY"}],
       note="CAL. B&P 7507.9: INVENTORY WITHIN 48 HOURS"),
    "hot", "listan: väska, manschett, bilbarnstol, $7")
add("Under it is a second list called charges. The law makes them write it out, an itemization of what they'll bill you for removing and storing your things.",
    real("CALIFORNIA LAW", "ITEMIZED", "removal and storage charges for your personal effects", B9),
    "hot", "avgiftslistan")
add("Their notice also has to disclose what you'll pay them to store the car itself and the things inside it.",
    label("DISCLOSED", "storage charges for the car and your personal effects", B10, bad=False),
    "vändning", "måste redovisas")
add("The law also says when that notice of seizure comes. A licensed repossessor has to serve it as soon as possible after taking the car.",
    label("AS SOON AS POSSIBLE", "the notice of seizure after the car is recovered", B10, bad=False),
    "vändning", "notice of seizure snarast")
add("There's one more number on the page, in capital letters. Your things will be disposed of after 60 days, if unclaimed.",
    sc("apartment", H(0.34, "shock", "hold", hold="letter"), [{"type": "letter", "x": 0.6, "title": "IF UNCLAIMED", "tag": "60 DAYS"}, CAL("DAY 2", 0.86)]),
    "hot", "60 dagar, sedan slängs sakerna")
add("That number is in the law, too. Personal effects have to be stored for at least 60 days, and only after that can they be thrown away.",
    real("CALIFORNIA LAW", "60 DAYS", "minimum time your personal effects must be stored", B9),
    "vändning", "60 dagar enligt lag")

# ---------------- NIVÅ 4 ----------------
add("Level four. The yard.", card("FOUR", "the yard"), "hot", "nivåkort 4", chapter="Level 4: The yard")
add("Marisol drives you out to the storage yard on her day off. It's behind a chain-link fence near the freeway, with a window and a buzzer.",
    sc("repo_yard", H(0.28, "worried", "down", walk=0.4), [{"type": "fence", "x": 0.7}],
       [F("Marisol", 0.84, "orange", "gray_bun", walk=0.62)], note="CAL. B&P 7507.9: STORED AT LEAST 60 DAYS"),
    "människor", "Marisol kör till depån")
add("Through the fence you can see your car in the third row. Same dent in the bumper. Same air freshener, shaped like a lemon.",
    sc("repo_yard", H(0.3, "sad", "reach", walk=0.44), [{"type": "car", "x": 0.72, "text": "ROW 3", "color": "silver"}, {"type": "fence", "x": 0.6}]),
    "hot", "bilen bakom staketet", silence=True)
add("The man at the window, Benny, slides your work bag and the car seat under a gate. You sign for them on a clipboard.",
    sc("repo_yard", H(0.32, "neutral", "hold", walk=0.4, hold="bag"), [{"type": "car_seat", "x": 0.56}],
       [F("Benny", 0.8, "navy", "short", say="Sign by the X.", cap=True)], note="CAL. B&P 7507.10: STORAGE CHARGES MUST BE DISCLOSED"),
    "lösning", "väskan och stolen tillbaka")
add("He asks about the license plates. If you want them, he says, they're on a shelf in the back. They can't charge you more than 60 days for those.",
    real("CALIFORNIA LAW", "60 DAYS MAX", "storage the agency can charge you for the license plates", B9),
    "vändning", "skyltar: max 60 dagars avgift")
add("Not every state goes that far. The FTC says that only in some states does the lender have to tell you what was found and how to get it back.",
    label("SOME STATES", "must tell you what personal items were found", FTC, bad=False),
    "vändning", "bara vissa delstater")
add("You ask the only question that matters. Can you just pay him and drive it home? Benny shakes his head and points at a phone number.",
    sc("repo_yard", H(0.32, "doubt", "point"), [{"type": "sign", "x": 0.64, "text": "RELEASES: CALL LENDER"}],
       [F("Benny", 0.82, "navy", "short", say="That's the lender's call.", cap=True)]),
    "hot", "bara långivaren kan släppa bilen")
add("In Marisol's car, you call the lender. A woman named Courtney reads your account and says a letter is coming, with your options and a date.",
    sc("car_interior", H(0.34, "worried", "hold", hold="phone"), [{"type": "phone", "x": 0.58, "text": "MESA AUTO FINANCE"}],
       [F("Marisol", 0.8, "orange", "gray_bun")], note="CAL. B&P 7507.9: PLATES, MAX 60 DAYS STORAGE"),
    "gåta", "Courtney: ett brev kommer")
add("You ask when. She says it goes out in the mail. Marisol starts the engine and says it again, softer this time.",
    sc("car_interior", H(0.34, "sad", "down"), friends=[F("Marisol", 0.8, "orange", "gray_bun", say="Spot fourteen's still empty.")]),
    "människor", "Marisol igen")

# ---------------- NIVÅ 5 ----------------
add("Level five. The waiting.", card("FIVE", "the waiting"), "hot", "nivåkort 5", chapter="Level 5: The waiting")
add("Every night you cross off one more square on the calendar. You take two buses to work, and your client sees you're late twice in one week.",
    sc("apartment", H(0.36, "sad", "point", walk=0.52), [CAL("DAY 21", 0.66)], note="FTC: LENDER CAN'T KEEP YOUR THINGS UNTIL TIME PASSES"),
    "hot", "kalendern dag 21, försenad två gånger")
add("Mr. Okafor doesn't complain. He gives you a bus pass his late wife never used, still in its plastic sleeve.",
    sc("client_home", H(0.3, "sad", "hold", walk=0.38, hold="bag"), friends=[F("Mr. Okafor", 0.74, "brown", "gray", say="Take it. She'd want it used.", glasses=True)]),
    "människor", "Okafors busskort")
add("The California rule for the letter you're waiting for is precise. The lender has to give at least 15 days' written notice before it sells the car.",
    real("CALIFORNIA LAW", "15 DAYS", "written notice before the lender disposes of the car", C2983),
    "vändning", "regel: 15 dagars varsel")
add("If the notice is mailed to someone outside California, it's 20 days instead of 15.",
    label("20 DAYS", "when the notice is mailed outside California", C2983, bad=False),
    "vändning", "20 dagar utanför Kalifornien")
add("It can be served in person, or sent by certified mail, return receipt requested, or plain first-class mail. Yours will come first class.",
    sc("apt_mailbox", H(0.32, "doubt", "reach", walk=0.44), [{"type": "mailbox", "x": 0.6, "text": "14B", "open": True}],
       note="CAL. CIVIL CODE 2983.2: AT LEAST 15 DAYS' NOTICE"),
    "hot", "hur brevet skickas")
add("And the statute adds a second clock, the one almost nobody reads. The notice has to be given within 60 days of the repossession.",
    real("CALIFORNIA LAW", "WITHIN 60 DAYS", "of the repossession, the notice of intent must be given", C2983),
    "gåta", "andra klockan: inom 60 dagar")
add("Day 30 comes and goes. Day 45. On day 58 you stop checking the mailbox, because you're starting to think nothing is coming at all.",
    {"type": "closeup", "location": "apartment", "expr": "sad", "look": -1, "thought": "DAY 58", "bad": True},
    "hot", "dag 58, inget brev")

# ---------------- NIVÅ 6 ----------------
add("Level six. The envelope.", card("SIX", "the envelope"), "hot", "nivåkort 6", chapter="Level 6: The envelope")
add("It comes on a Thursday in May, in a plain white envelope. Notice of Intent to Dispose of Motor Vehicle, it says, in bold.",
    sc("apt_mailbox", H(0.3, "shock", "hold", walk=0.38, hold="letter"), [{"type": "letter", "x": 0.6, "title": "NOTICE OF INTENT", "tag": "TO DISPOSE"}],
       note="CAL. CIVIL CODE 2983.2: GIVEN WITHIN 60 DAYS"),
    "hot", "brevet kommer i maj")
add("Inside are the options the law requires it to list. First, a right to redeem the car, by paying everything you still owe on the contract.",
    real("CALIFORNIA LAW", "REDEEM", "by paying in full what you owe on the contract", C2983),
    "vändning", "rätt att lösa ut: hela skulden")
add("Your payoff is 11,460 dollars. You have 312 in checking and a jar of quarters on the counter.",
    sc("apartment", H(0.34, "shock", "hold", hold="letter"), [{"type": "letter", "x": 0.58, "title": "PAYOFF", "tag": "$11,460"}, {"type": "jar", "x": 0.82, "text": "$312"}]),
    "hot", "lösen $11 460 – du har $312")
add("Second, a conditional right to reinstate. That means catching up instead of paying it all, until 15 days after the notice was given or mailed.",
    real("CALIFORNIA LAW", "REINSTATE", "a conditional right, for 15 days after the notice", C2983),
    "vändning", "villkorlig återupptagning, 15 dagar")
add("Reinstating isn't unlimited. Nolo's summary of the rule says you can do it once every 12 months, and twice at most over the life of the loan.",
    label("1 IN 12 MONTHS", "and no more than twice over the loan", NOLO, bad=False),
    "vändning", "en gång per 12 mån, max två")
add("Reinstating would cost 1,944 dollars by now. Four missed payments, plus repossession and storage fees that keep adding a line every week.",
    {"type": "board", "title": "TO GET IT BACK", "lines": ["4 missed payments: $1,944", "repossession + storage fees", "or pay it all: $11,460"], "result": "you have $312"},
    "hot", "att återuppta: $1 944 + avgifter")
add("The notice also has to warn you what a shortfall would cost. You'd owe the deficiency balance, plus interest at the rate in your contract.",
    real("CALIFORNIA LAW", "PLUS INTEREST", "a deficiency balance grows at the contract rate", C2983),
    "hot", "deficiency + avtalsränta")
add("You don't look at the postmark. You're reading the bold warning on the back, the one the statute makes them print in capital letters.",
    sc("apartment", H(0.34, "worried", "hold", hold="letter"), [{"type": "letter", "x": 0.6, "title": "YOU MAY BE SUBJECT", "tag": "TO SUIT"}],
       note="NOLO: REINSTATE ONCE PER 12 MONTHS, TWICE MAX"),
    "gåta", "du tittar inte på poststämpeln")
add("It says you may be subject to suit and liability if the car sells for less than what you owe.",
    label("SUBJECT TO SUIT", "if the sale doesn't cover what you owe", C2983),
    "hot", "varningen om stämning")

# ---------------- NIVÅ 7 ----------------
add("Level seven. Ten more days.", card("SEVEN", "ten more days"), "hot", "nivåkort 7", chapter="Level 7: Ten more days")
add("There's one line you almost miss, in small print near the bottom. You can ask for more time, but only if you ask in writing.",
    real("CALIFORNIA LAW", "+10 DAYS", "added to the redemption period, on written request", C2983),
    "vändning", "+10 dagar skriftligen")
add("You write the request by hand on a page from your nephew's notebook. You scan it at the library and mail a copy too.",
    sc("library", H(0.3, "neutral", "hold", walk=0.42, hold="letter"), [{"type": "scanner", "x": 0.62}, {"type": "letter", "x": 0.82, "title": "REQUEST", "tag": "10 MORE DAYS"}],
       note="CAL. CIVIL CODE 2983.2: WRITTEN REQUEST = 10 MORE DAYS"),
    "lösning", "begäran på papper från brorsonens block")
add("Then you try to find 1,944 dollars in 25 days. You pick up four weekend shifts and sell the TV you bought for the Super Bowl.",
    sc("apartment", H(0.36, "worried", "point", walk=0.5), [CAL("+10 DAYS", 0.66), {"type": "jar", "x": 0.84, "text": "$1,120"}]),
    "hot", "jakten på $1 944 på 25 dagar")
add("Marisol offers 300 dollars from her coffee can. You take it, and you both pretend it's a loan.",
    sc("apt_door", H(0.32, "sad", "hold", walk=0.4), friends=[F("Marisol", 0.74, "orange", "gray_bun", say="Pay me when the spot's full.", walk=0.62)], note="CAL. CIVIL CODE 2983.2: +10 DAYS ON WRITTEN REQUEST"),
    "människor", "Marisols kaffeburk")
add("On the last day you have 1,420 dollars in a jar. Courtney on the phone is polite and exact. It isn't enough.",
    {"type": "closeup", "location": "apartment", "expr": "sad", "look": -1, "thought": "$524 SHORT", "bad": True},
    "hot", "$1 420 räcker inte", silence=True)

# ---------------- NIVÅ 8 ----------------
add("Level eight. The auction.", card("EIGHT", "the auction"), "hot", "nivåkort 8", chapter="Level 8: The auction")
add("Your notice already told you where it would happen. For a public sale, the CFPB says the lender must tell you the date, the time and the place.",
    real("CONSUMER FINANCIAL PROTECTION BUREAU", "DATE, TIME, PLACE", "you must be told for a public sale", CFPB),
    "vändning", "offentlig auktion: datum, tid, plats")
add("You go, mostly so you can say goodbye to the lemon air freshener. Rows of cars wait under a tin roof, numbers painted on the windshields.",
    sc("auction_lot", H(0.28, "sad", "down", walk=0.4), [{"type": "car", "x": 0.66, "text": "LOT 117", "color": "silver"}],
       note="CFPB: PUBLIC SALE = DATE, TIME AND PLACE IN WRITING"),
    "hot", "auktionen, lot 117")
add("Lot 117 takes 40 seconds. The auctioneer starts at 4,000, a man in a gray hoodie raises a card, and it's done at 5,900 dollars.",
    sc("auction_lot", H(0.28, "shock", "down"), [{"type": "sign", "x": 0.62, "text": "LOT 117|SOLD $5,900"}],
       [F("Bidder", 0.84, "gray", "short", say="Fifty-nine.")]),
    "hot", "såld för $5 900 på 40 sekunder")
add("A private sale would work differently. Then the lender only has to tell you the date after which your car could be sold.",
    label("PRIVATE SALE", "you're told the date after which it could be sold", CFPB, bad=False),
    "vändning", "privat försäljning: bara datum")
add("If it had sold for more than you owed, the extra would be yours. The statute says any surplus goes back to the buyer within 45 days of the sale.",
    real("CALIFORNIA LAW", "45 DAYS", "to return any surplus after the sale", C2983),
    "vändning", "överskott inom 45 dagar")
add("There is no surplus. 5,900 dollars is about half of what you owed, and you already know what the other half is called.",
    {"type": "closeup", "location": "auction_lot", "expr": "sad", "look": 1, "thought": "THE OTHER HALF", "bad": True},
    "gåta", "inget överskott – andra halvan")

# ---------------- NIVÅ 9 ----------------
add("Level nine. The other half.", card("NINE", "the other half"), "hot", "nivåkort 9", chapter="Level 9: The other half")
add("The FTC has a word for it. If you owed 15,000 dollars and the car brought in 8,000, the 7,000 dollar gap is called the deficiency.",
    real("FEDERAL TRADE COMMISSION", "DEFICIENCY", "what's left when the sale doesn't cover the loan", FTC),
    "vändning", "deficiency förklaras")
add("The CFPB uses smaller numbers. Owe 10,000, sell for 7,500, and you owe the 2,500 dollar deficiency plus the fees for repossessing it.",
    real("CONSUMER FINANCIAL PROTECTION BUREAU", "$2,500", "owed on $10,000 after a $7,500 sale, plus repo fees", CFPB),
    "hot", "CFPB-exemplet")
add("Yours comes in July. Balance 11,460, plus 490 dollars in repossession and sale costs, minus the 5,900. You owe 6,050 dollars for a car you don't have.",
    {"type": "board", "title": "THE OTHER HALF", "lines": ["balance owed: $11,460", "repo + sale costs: $490", "sold for: minus $5,900"], "result": "deficiency: $6,050"},
    "hot", "$6 050 för en bil du inte har")
add("You have a right to see how they got there. L.A. County's consumer guide says you can ask for an itemized statement up to a year after the sale.",
    label("1 YEAR", "to ask for an itemized statement of the sale", LAC, bad=False),
    "vändning", "begär specifikation inom 1 år")
add("Once you ask, the finance company has 45 days to send it.",
    sc("library", H(0.3, "neutral", "hold", walk=0.4, hold="letter"), [{"type": "letter", "x": 0.6, "title": "REQUEST", "tag": "ITEMIZED STATEMENT"}],
       note="L.A. COUNTY DCBA: 45 DAYS TO SEND THE STATEMENT"),
    "lösning", "45 dagar att svara")
add("In September, the statement is replaced by something heavier. A summons. Mesa Auto Finance is suing you for 6,050 dollars, plus interest.",
    sc("apt_door", H(0.32, "shock", "hold", walk=0.38, hold="letter"), [{"type": "letter", "x": 0.6, "title": "SUMMONS", "tag": "$6,050 + INTEREST"}]),
    "hot", "stämningen i september")
add("You take it to the court's self-help center on a Tuesday. The woman at the desk prints the statute and slides it across, with a highlighter.",
    sc("self_help_center", H(0.3, "worried", "hold", walk=0.4, hold="letter"),
       friends=[F("Dolores", 0.76, "teal", "long", say="Read the whole section.", glasses=True)],
       note="CAL. CIVIL CODE 2983.2: SURPLUS BACK WITHIN 45 DAYS"),
    "människor", "självhjälpscentret")
add("She doesn't tell you what to do. She just says most people read the top half and stop.",
    {"type": "closeup", "location": "self_help_center", "expr": "doubt", "look": -1, "thought": "PAGE 2?", "bad": True},
    "gåta", "de flesta slutar läsa halvvägs")

# ---------------- NIVÅ 10 ----------------
add("Level ten. The postmark.", card("TEN", "the postmark"), "hot", "nivåkort 10", chapter="Level 10: The postmark")
add("On page two, the sentence is plain. You're liable for a deficiency only if the notice was given within 60 days of the repossession.",
    real("CALIFORNIA LAW", "ONLY IF", "the notice was given within 60 days of the repossession", C2983),
    "vändning", "gåtan: bara om varslet kom inom 60 dagar", silence=True)
add("You dig the white envelope out of the kitchen drawer. The postmark is stamped in purple ink. May 6.",
    sc("apartment", H(0.34, "shock", "hold", walk=0.4, hold="letter"), [{"type": "envelope", "x": 0.6, "text": "POSTMARK|MAY 6"}]),
    "vändning", "poststämpeln: 6 maj")
add("You turn to the calendar and count the red squares from March 3. The car was taken on day zero. The notice left the post office on day 64.",
    sc("apartment", H(0.36, "shock", "point", walk=0.52), [CAL("MAR 3 TO MAY 6|DAY 64", 0.66)],
       note="CAL. CIVIL CODE 2983.2: DEFICIENCY ONLY IF NOTICE WITHIN 60 DAYS"),
    "vändning", "dag 64 – fyra dagar för sent")
add("Four days late. That's why the postmark is worth 6,050 dollars. That's the answer you file with the court, with a copy of the envelope stapled on top.",
    sc("court_hall", H(0.3, "neutral", "hold", walk=0.42, hold="letter"), [{"type": "envelope", "x": 0.62, "text": "MAY 6|DAY 64"}]),
    "lösning", "svaret till domstolen")
add("Six weeks later, Mesa's lawyer files a request to dismiss the case. It's one page long. It doesn't say why, and it doesn't have to.",
    sc("apartment", H(0.34, "smirk", "hold", hold="letter"), [{"type": "letter", "x": 0.6, "title": "REQUEST FOR DISMISSAL", "tag": "1 PAGE"}],
       note="CAL. CIVIL CODE 2983.2: NOTICE WITHIN 60 DAYS OF REPOSSESSION"),
    "vändning", "fallet avskrivs")
add("Here is what the envelope doesn't erase. The CFPB says a repossession can stay on your credit reports for up to seven years.",
    real("CONSUMER FINANCIAL PROTECTION BUREAU", "7 YEARS", "a repossession can stay on your credit reports", CFPB),
    "hot", "7 år i kreditupplysningen")
add("The FTC adds the other part. Even after the car is gone, the creditor may still report the late payments and the repossession.",
    label("STILL REPORTED", "late payments and the repossession itself", FTC),
    "hot", "rapporteras ändå")
add("You paid 486 dollars a month for 19 months on a car that sold for 5,900 dollars in 40 seconds. You'll be applying for the next one with that on your file.",
    {"type": "board", "title": "WHAT SPOT 14 COST", "lines": ["19 payments made: $9,234", "car sold for: $5,900", "deficiency claimed: $6,050"], "result": "on your credit up to 7 years"},
    "vändning", "summeringen", chapter="The end: What it cost")

# ---------------- SLUT / CYKEL ----------------
add("In November you buy a 2011 hatchback from a coworker's cousin, for 3,100 dollars in cash. No loan. It smells like old french fries.",
    sc("apt_lot_day", H(0.3, "smirk", "hold", walk=0.42, hold="keys"), [{"type": "car", "x": 0.6, "text": "2011 HATCHBACK", "color": "blue"}],
       note="CFPB: A REPOSSESSION CAN STAY UP TO 7 YEARS"),
    "callback", "ny bil kontant, $3 100")
add("You park it in spot 14 and hang the lemon air freshener from the mirror. Benny mailed it back with the plates, in a padded envelope.",
    sc("apt_lot_day", H(0.32, "smirk", "reach", walk=0.5), [{"type": "car", "x": 0.6, "text": "14", "color": "blue"}]),
    "callback", "citrondoften tillbaka")
add("Marisol comes down the stairs with her coffee can and doesn't say anything about the 300 dollars. She just looks at the asphalt and smiles.",
    sc("apt_lot_day", H(0.3, "smirk", "down"), [{"type": "car", "x": 0.56, "text": "14", "color": "blue"}],
       [F("Marisol", 0.82, "orange", "gray_bun", say="Spot fourteen's full.", walk=0.72)], note="CFPB: UP TO 7 YEARS ON YOUR CREDIT REPORTS"),
    "callback", "Marisol: Spot fourteen's full")
add("A month later, a new neighbor named Kai moves into 2C. He has a nearly new pickup and a payment app that pings at 6.",
    sc("apt_lot_day", H(0.28, "neutral", "down"), [{"type": "car", "x": 0.7, "text": "SPOT 15", "color": "red"}],
       [F("Kai", 0.86, "green", "short", say="Morning!", walk=0.76)], note="FTC: LATE PAYMENTS CAN STILL BE REPORTED"),
    "callback", "nya grannen Kai")
add("At 3:12 one night, you hear a diesel engine slow down in the lot. You get up, pull back the curtain, and count the spots.",
    sc("apt_lot_night", H(0.3, "worried", "reach", walk=0.36), [dict(TOW, x=0.74, lift=False)]),
    "callback", "03:12 igen – motorljudet", silence=True)
add("The truck idles beside spot 15 for a long moment. Then it keeps rolling, out past the dumpsters, and the street goes quiet again.",
    sc("apt_lot_night", H(0.32, "sad", "down"), [dict(TOW, x=0.9, lift=False), {"type": "car", "x": 0.56, "text": "SPOT 15", "color": "red"}],
       note="CAL. CIVIL CODE 2983.2: 15 DAYS' NOTICE BEFORE ANY SALE"),
    "callback", "bilen rullar vidare")
add("In the morning you tape a piece of paper to Kai's door. It's one line, in red marker. Count the days. Keep the envelope.",
    sc("apt_door", H(0.32, "neutral", "hold", walk=0.4, hold="letter"), [{"type": "letter", "x": 0.62, "title": "COUNT THE DAYS.", "tag": "KEEP THE ENVELOPE."}]),
    "callback", "lappen till Kai")
add("So tell the truth in the comments. Do you know where your car is right now, and how many days behind it would take to lose it?",
    label("SPOT 14", "do you know how many days behind it takes?", None, bad=False),
    "callback", "fråga till tittaren")

# ---------------- bygg ----------------
scenes, beats, t = [], [], 0.0
for say, vis, typ, text, extra in S:
    s = {"say": say, "visual": vis}
    s.update(extra)
    scenes.append(s)
    beats.append({"t": f"{int(t // 60)}:{int(t % 60):02d}", "typ": typ, "text": text})
    t += max(len(say.split()) / W + 0.45, 2.0)

json.dump({"scenes": scenes, "beats": beats}, open("dac29_core.json", "w"), ensure_ascii=False)
print(len(scenes), "scener", sum(len(s["say"].split()) for s in scenes), "ord", f"{t/60:.1f} min")
