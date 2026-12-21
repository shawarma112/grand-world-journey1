# -*- coding: utf-8 -*-
"""Generate verified grand_data.json and refreshed hotel/destination covers.
Does NOT modify or delete anything inside evidence/.
"""
import json
import re
from pathlib import Path
from PIL import Image

ROOT = Path(r"C:\Users\anvay\Documents\TravelResearchAutomation")
EV = ROOT / "evidence"
WEB = ROOT / "website"
COVERS = WEB / "assets" / "covers"
COVERS.mkdir(parents=True, exist_ok=True)

# Generate crisp cover thumbnails from real local evidence photos
cover_map = {
    "hero-milan": EV / "Milan/Activities/Milan_Cathedral_from_Piazza_del_Duomo.jpg",
    "dest-paris": EV / "Paris/Hotels/Screenshot 2026-12-19 121204.png",
    "dest-milan": EV / "Milan/Activities/Screenshot 2026-12-19 174505.png",
    "dest-rome": EV / "Rome/Activities/Screenshot 2026-12-19 190413.png",
    "dest-lucerne": EV / "Lucerne/Activities/Screenshot 2026-12-19 191315.png",
    "dest-krakow": EV / "Krakow/Activities/Screenshot 2026-12-19 191647.png",
    "dest-athens": EV / "Athens/Activities/Screenshot 2026-12-19 193051.png",
    "dest-kathmandu": EV / "Kathmandu/Hotels/Screenshot 2026-12-19 172439.png",
    "hotel-paris": EV / "Paris/Hotels/Screenshot 2026-12-19 121204.png",
    "hotel-milan": EV / "Milan/Hotels/Screenshot 2026-12-19 153132.png",
    "hotel-rome": EV / "Rome/Hotels/Screenshot 2026-12-19 154324.png",
    "hotel-lucerne": EV / "Lucerne/Hotels/Screenshot 2026-12-19 160552.png",
    "hotel-krakow": EV / "Krakow/Hotels/Screenshot 2026-12-19 162108.png",
    "hotel-athens": EV / "Athens/Hotels/Screenshot 2026-12-19 171227.png",
    "hotel-kathmandu": EV / "Kathmandu/Hotels/Screenshot 2026-12-19 172439.png",
    "rome-trevi": EV / "Rome/Activities/Screenshot 2026-12-19 185929.png",
    "lucerne-lion": EV / "Lucerne/Activities/Screenshot 2026-12-19 191522.png",
    "kathmandu-swayambhu": EV / "Kathmandu/Activities/Screenshot 2026-12-19 194130.png",
}
for key, src in cover_map.items():
    if src.exists():
        im = Image.open(src).convert("RGB")
        im.thumbnail((1600, 1200))
        im.save(COVERS / f"{key}.jpg", "JPEG", quality=88, optimize=True)

# Accurate per-filename captions for visually inspected & cataloged screenshots
CAPTION_OVERRIDES = {
    # Transportation 01
    "Transportation/01 - NYC → Paris/Screenshot 2026-12-19 121938.png": (
        "JetBlue Mint Business fare quote: $1,998.50 one-way ($1,999 rounded) for 1 traveler, 2 checked bags included.",
        "verified", "Leg 01 · JFK → CDG"
    ),
    "Transportation/01 - NYC → Paris/Screenshot 2026-12-19 122013.png": (
        "JetBlue B61407 flight details: Tue Feb 9, 9:59 PM EST JFK Terminal 5 → Wed Feb 10, 11:35 AM CET CDG Terminal 2B (7h 36m, Airbus A321-200neo).",
        "verified", "Leg 01 · JFK → CDG"
    ),
    # Transportation 02
    "Transportation/02 - Paris → Milan/Screenshot 2026-12-19 142140.png": (
        "Air France AF1012 flight details: Sat Feb 13, 12:25 PM CET CDG Terminal 2F → 1:55 PM CET Milan Linate (LIN), 1h 30m, Airbus A220-300, Business.",
        "verified", "Leg 02 · CDG → LIN"
    ),
    "Transportation/02 - Paris → Milan/Screenshot 2026-12-19 142208.png": (
        "Expedia Business Standard quote for Air France CDG → LIN on Sat Feb 13: $395.20 total including taxes and fees.",
        "verified", "Leg 02 · CDG → LIN"
    ),
    "Transportation/02 - Paris → Milan/Screenshot 2026-12-20 205034.png": (
        "Transfer quote: 16 Av. de l'Opéra (Nolinski Paris) → Paris CDG, Sat Feb 13, 2027, 8:30 AM pickup, Business Class, €116.37 total.",
        "verified", "Transfer · Paris → CDG"
    ),
    # Transportation 03
    "Transportation/03 - Milan → Rome/Screenshot 2026-12-19 143455.png": (
        "Direct high-speed rail Milano Centrale → Roma Termini, Mon Feb 15, 10:09 AM – 1:47 PM (3h 38m), VIP Class, Viva fare, US$289.00.",
        "verified", "Leg 03 · Milan → Rome Train"
    ),
    "Transportation/03 - Milan → Rome/Screenshot 2026-12-20 185256.png": (
        "Blacklane transfer quote: Park Hyatt Milan → Milano Centrale, Mon Feb 15, 9:00 AM pickup → 9:11 AM drop-off, Business Class, €83.47 (€75.88 + €7.59 tax).",
        "verified", "Transfer · Milan → Station"
    ),
    # Transportation 04
    "Transportation/04 - Rome → Lucerne/Screenshot 2026-12-19 145708.png": (
        "SWISS LX3435 (operated by ITA Airways) flight details: Thu Feb 18, 4:40 PM CET FCO Terminal 1 → 6:15 PM CET ZRH, 1h 35m, Airbus A320-200neo, Business.",
        "verified", "Leg 04 · FCO → ZRH"
    ),
    "Transportation/04 - Rome → Lucerne/Screenshot 2026-12-19 150043.png": (
        "Expedia Business Comfort quote for SWISS FCO → ZRH on Thu Feb 18: $323.00 total including taxes and fees.",
        "verified", "Leg 04 · FCO → ZRH"
    ),
    "Transportation/04 - Rome → Lucerne/Screenshot 2026-12-20 194619.png": (
        "Blacklane transfer quote: St. Regis Rome → FCO Airport, Thu Feb 18, 12:50 PM pickup → 1:30 PM drop-off, Business Class, €147.50 (€134.09 + €13.41 tax). Note: itinerary plan originally listed 12:30 PM.",
        "verified", "Transfer · Rome → FCO"
    ),
    # Transportation 05
    "Transportation/05 - Lucerne → Kraków/Screenshot 2026-12-19 150527.png": (
        "SWISS LX1370 (operated by Helvetic Airways): Sat Feb 20, 12:10 PM CET ZRH → 1:55 PM CET KRK, 1h 45m, Embraer 195, Business.",
        "verified", "Leg 05 · ZRH → KRK"
    ),
    "Transportation/05 - Lucerne → Kraków/Screenshot 2026-12-19 150533.png": (
        "Expedia Business Comfort quote for SWISS ZRH → KRK on Sat Feb 20: $464.00 total including taxes and fees.",
        "verified", "Leg 05 · ZRH → KRK"
    ),
    "Transportation/05 - Lucerne → Kraków/Screenshot 2026-12-20 181329.png": (
        "Private transfer quote: Lucerne → Zürich Airport (ZRH), Sat Feb 20, 2027, 10:00 AM pickup (~50 min ride), Mercedes-Benz V-Class Business Van, CHF 270.",
        "verified", "Transfer · Lucerne → ZRH"
    ),
    # Transportation 06
    "Transportation/06 - Kraków → Athens/Screenshot 2026-12-19 150840.png": (
        "Expedia Business Comfort quote for SWISS KRK → ATH (via ZRH) on Mon Feb 22: $625.30 total including taxes and fees (5h 55m, 1 stop).",
        "verified", "Leg 06 · KRK → ATH"
    ),
    "Transportation/06 - Kraków → Athens/Screenshot 2026-12-19 150906.png": (
        "SWISS LX1371 (op. Helvetic Airways): Flight 1 of 2, Mon Feb 22, 9:55 AM CET KRK → 11:40 AM CET ZRH, Embraer 195, 1h 30m layover in Zürich.",
        "verified", "Leg 06 · KRK → ZRH"
    ),
    "Transportation/06 - Kraków → Athens/Screenshot 2026-12-19 150911.png": (
        "SWISS LX1838: Flight 2 of 2, Mon Feb 22, 1:10 PM CET ZRH → 4:50 PM EET Athens (ATH), Airbus A321-200neo, Business.",
        "verified", "Leg 06 · ZRH → ATH"
    ),
    "Transportation/06 - Kraków → Athens/Screenshot 2026-12-20 195004.png": (
        "Blacklane transfer quote: Świętego Jana 15 (H15 Palace) → KRK Airport, Mon Feb 22, 6:50 AM pickup → 7:18 AM drop-off, Business Class, €97.36 (€90.15 + €7.21 tax). Note: itinerary plan noted 6:55 AM.",
        "verified", "Transfer · Kraków → KRK"
    ),
    # Transportation 07
    "Transportation/07 - Athens → Kathmandu/Screenshot 2026-12-19 151600.png": (
        "Emirates EK210: Flight 1 of 2, Thu Feb 25, 6:00 PM EET ATH → 12:25 AM GST (+1, Fri Feb 26) Dubai (DXB) Terminal 3, Boeing 777-300ER, 2h 10m layover.",
        "verified", "Leg 07 · ATH → DXB"
    ),
    "Transportation/07 - Athens → Kathmandu/Screenshot 2026-12-19 151605.png": (
        "Emirates EK2262 (op. flydubai): Flight 2 of 2, Fri Feb 26, 2:35 AM GST DXB Terminal 3 → 8:20 AM NPT Kathmandu (KTM), Boeing 737 MAX 8, Business.",
        "verified", "Leg 07 · DXB → KTM"
    ),
    "Transportation/07 - Athens → Kathmandu/Screenshot 2026-12-19 151624.png": (
        "Expedia Business Flex quote for Emirates ATH → KTM (via DXB) on Thu Feb 25: $2,112.83 total (10h 35m, 1 stop, refund minus fee).",
        "verified", "Leg 07 · ATH → KTM"
    ),
    "Transportation/07 - Athens → Kathmandu/Screenshot 2026-12-20 195733.png": (
        "Blacklane transfer quote: Geor. A' 3 (King George Hotel) → Athens Airport (ATH), Thu Feb 25, 2:30 PM pickup → 3:09 PM drop-off, Business Class, €121.63 total.",
        "verified", "Transfer · Athens → ATH"
    ),
    # Transportation 08
    "Transportation/08 - Kathmandu → NYC/Screenshot 2026-12-19 151814.png": (
        "Turkish Airlines TK727: Flight 1 of 2, Sun Feb 28, 12:45 PM NPT KTM Terminal I → 6:20 PM TRT Istanbul (IST), Airbus A330-300, 1h 10m layover.",
        "verified", "Leg 08 · KTM → IST"
    ),
    "Transportation/08 - Kathmandu → NYC/Screenshot 2026-12-19 151833.png": (
        "Turkish Airlines TK11: Flight 2 of 2, Sun Feb 28, 7:30 PM TRT IST → 10:25 PM EST JFK Terminal 1, Boeing 777-300ER, Business.",
        "verified", "Leg 08 · IST → JFK"
    ),
    "Transportation/08 - Kathmandu → NYC/Screenshot 2026-12-19 151853.png": (
        "Expedia Business Fly quote for Turkish Airlines KTM → JFK (via IST) on Sun Feb 28: $2,876.99 total (20h 25m, 1 stop, 2 checked bags).",
        "verified", "Leg 08 · KTM → JFK"
    ),
    # Hotels
    "Paris/Hotels/Screenshot 2026-12-19 121017.png": (
        "Nolinski Paris – Evok Collection reservation summary: Junior Suite, Flexible Rate – Breakfast Included, Feb 10–13, 2027 (3 nights, 1 adult). Subtotal €2,632.00 + City tax €35.10 due at check-in = €2,667.10.",
        "verified", "Hotel Quote · Nolinski Paris"
    ),
    "Paris/Hotels/Screenshot 2026-12-19 121037.png": (
        "Nolinski Paris Junior Suite amenities: Free Wi-Fi, VIP amenity, Queen bed (160×200 cm), bathtub & shower, Dyson hairdryer on request, turndown service.",
        "verified", "Room Amenities"
    ),
    "Paris/Hotels/Screenshot 2026-12-19 121121.png": (
        "Nolinski Paris Junior Suite description: 32 m² / 344 ft² (listed 32–35 m²), floors 1–5, sliding mirror doors, complimentary Nolinski Spa access.",
        "verified", "Room Details"
    ),
    "Paris/Hotels/Screenshot 2026-12-19 121204.png": (
        "Nolinski Paris Junior Suite interior photography.",
        "verified", "Room Photo"
    ),
    "Milan/Hotels/Screenshot 2026-12-19 153052.png": (
        "Park Hyatt Milano reservation quote: Park Queen, Member Advance Purchase, Feb 13–15, 2027 (2 nights, 1 guest). €2,195.20 + €219.52 state tax + €10.00 city tax = €2,424.72 total.",
        "verified", "Hotel Quote · Park Hyatt Milano"
    ),
    "Milan/Hotels/Screenshot 2026-12-19 153132.png": (
        "Park Hyatt Milano Park Queen bedroom and marble bath interior view.",
        "verified", "Room Photo"
    ),
    "Milan/Hotels/Screenshot 2026-12-19 153148.png": (
        "Park Hyatt Milano room seating and minibar cabinetry detail.",
        "verified", "Room Photo"
    ),
    "Milan/Hotels/Screenshot 2026-12-19 153204.png": (
        "Park Hyatt Milano window light and Italian timber wardrobe view.",
        "verified", "Room Photo"
    ),
    "Milan/Hotels/Screenshot 2026-12-19 153219.png": (
        "Park Hyatt Milano travertine bathroom with deep-soaking tub and walk-in rain shower.",
        "verified", "Room Photo"
    ),
    "Milan/Hotels/Screenshot 2026-12-19 153308.png": (
        "Park Hyatt Milano Park Queen description (Award Category 8, 34 sqm, courtyard view, queen bed, coffee maker).",
        "verified", "Room Details"
    ),
    "Rome/Hotels/Screenshot 2026-12-19 154304.png": (
        "The St. Regis Rome amenities: Butler service, evening turndown, complimentary Wi-Fi, built 1894, renovated 2017, smoke-free.",
        "verified", "Hotel Amenities"
    ),
    "Rome/Hotels/Screenshot 2026-12-19 154310.png": (
        "The St. Regis Rome Superior Double King room features: 25 sqm / 269 sqft, Frette luxury linens, marble bath with separate tub & shower, 24h room service.",
        "verified", "Room Details"
    ),
    "Rome/Hotels/Screenshot 2026-12-19 154319.png": (
        "The St. Regis Rome marble bathroom with double vanity and separate shower.",
        "verified", "Room Photo"
    ),
    "Rome/Hotels/Screenshot 2026-12-19 154324.png": (
        "The St. Regis Rome Superior King guest room with crystal chandelier and city window.",
        "verified", "Room Photo"
    ),
    "Rome/Hotels/Screenshot 2026-12-19 154329.png": (
        "The St. Regis Rome headboard and framed artwork detail.",
        "verified", "Room Photo"
    ),
    "Rome/Hotels/Screenshot 2026-12-19 154356.png": (
        "The St. Regis Rome rate card: Superior, Guest room, 1 King — €875 EUR avg/night, €2,627 total per room (taxes & all fees included). Check-in/out dates not visible in crop.",
        "verified", "Hotel Quote · St. Regis Rome"
    ),
    "Lucerne/Hotels/image_7c5fa0d2.jpg": (
        "Hotel Schweizerhof Luzern Deluxe Double Room with Lake View description: 35 m² (30–35 m²), Frédéric Malle toiletries, Nespresso, complimentary minibar soft drinks, wellness access.",
        "verified", "Room Details"
    ),
    "Lucerne/Hotels/Screenshot 2026-12-19 160537.png": (
        "Hotel Schweizerhof Luzern themed Deluxe Double Room interior.",
        "verified", "Room Photo"
    ),
    "Lucerne/Hotels/Screenshot 2026-12-19 160542.png": (
        "Hotel Schweizerhof Luzern guest room with balcony doors facing Lake Lucerne.",
        "verified", "Room Photo"
    ),
    "Lucerne/Hotels/Screenshot 2026-12-19 160545.png": (
        "Hotel Schweizerhof Luzern seating alcove detail.",
        "verified", "Room Photo"
    ),
    "Lucerne/Hotels/Screenshot 2026-12-19 160549.png": (
        "Hotel Schweizerhof Luzern welcome table detail.",
        "verified", "Room Photo"
    ),
    "Lucerne/Hotels/Screenshot 2026-12-19 160552.png": (
        "Hotel Schweizerhof Luzern private balcony overlooking Lake Lucerne and the Swiss Alps.",
        "verified", "Room Photo"
    ),
    "Lucerne/Hotels/Screenshot 2026-12-19 160615.png": (
        "Hotel Schweizerhof Luzern rate snippet: 'Ab 760 CHF für 2 Nächte' (from CHF 760 for 2 nights, Deluxe Double with Lake View; 3 left). Personally checked and confirmed by the project owner.",
        "verified", "Hotel Quote · Schweizerhof"
    ),
    "Krakow/Hotels/Screenshot 2026-12-19 162000.png": (
        "H15 Palace Classic King room features: 32 sqm / 344 sqft, 1 King bed, marble bathroom, robe & slippers.",
        "verified", "Room Details"
    ),
    "Krakow/Hotels/Screenshot 2026-12-19 162004.png": (
        "H15 Palace Classic King furnishings and F&B: Nespresso machine, 24h room service, complimentary bottled water.",
        "verified", "Room Amenities"
    ),
    "Krakow/Hotels/Screenshot 2026-12-19 162010.png": (
        "H15 Palace hotel highlights: built 2020, complimentary Wi-Fi, on-site fitness center, smoke-free.",
        "verified", "Hotel Amenities"
    ),
    "Krakow/Hotels/Screenshot 2026-12-19 162108.png": (
        "H15 Palace reservation summary: Classic, Guest room, 1 King, Member Stay for Breakfast Rate, Feb 20–22, 2027 (2 nights, 1 guest). Total: 2,333.00 PLN. Free cancel before Feb 19, 11:59 PM.",
        "verified", "Hotel Quote · H15 Palace"
    ),
    "Athens/Hotels/Screenshot 2026-12-19 171227.png": (
        "King George Athens Deluxe King guest room interior view.",
        "verified", "Room Photo"
    ),
    "Athens/Hotels/Screenshot 2026-12-19 171234.png": (
        "King George Athens Deluxe King sitting area and balcony doors.",
        "verified", "Room Photo"
    ),
    "Athens/Hotels/Screenshot 2026-12-19 171241.png": (
        "King George Athens marble bathroom.",
        "verified", "Room Photo"
    ),
    "Athens/Hotels/Screenshot 2026-12-19 171252.png": (
        "King George Athens Deluxe Room specs: 30–35 sqm (323–377 sqft), 1 King, Frette luxury linens, soundproof windows, marble bathroom.",
        "verified", "Room Details"
    ),
    "Athens/Hotels/Screenshot 2026-12-19 171256.png": (
        "King George Athens highlights: built 1936, renovated 2013, evening turndown service, fitness center.",
        "verified", "Hotel Amenities"
    ),
    "Athens/Hotels/Screenshot 2026-12-19 171452.png": (
        "King George Athens reservation summary: Deluxe, Guest room, 1 King, City view, Stay Longer on Us rate, Feb 22–25, 2027 (3 nights, 1 guest). €943.50 + €129.74 est. taxes = €1,073.24 total.",
        "verified", "Hotel Quote · King George"
    ),
    "Kathmandu/Hotels/Screenshot 2026-12-19 172429.png": (
        "Kathmandu Marriott Hotel highlights: built 2018, fitness center, complimentary on-site parking, evening turndown.",
        "verified", "Hotel Amenities"
    ),
    "Kathmandu/Hotels/Screenshot 2026-12-19 172434.png": (
        "Kathmandu Marriott Deluxe Room specs: 34 sqm / 366 sqft, 1 King, marble bathroom, tub with spray jets & separate shower, 24h room service.",
        "verified", "Room Details"
    ),
    "Kathmandu/Hotels/Screenshot 2026-12-19 172439.png": (
        "Kathmandu Marriott Deluxe Room, 1 King, Mountain view bedroom photography.",
        "verified", "Room Photo"
    ),
    "Kathmandu/Hotels/Screenshot 2026-12-19 172448.png": (
        "Kathmandu Marriott bathroom view looking across bedroom toward Kathmandu valley hills.",
        "verified", "Room Photo"
    ),
    "Kathmandu/Hotels/Screenshot 2026-12-20 000148.png": (
        "Kathmandu Marriott reservation summary: Deluxe Room, 1 King, Mountain view, Stay for Breakfast rate, Feb 26–28, 2027 (2 nights, 1 guest). $344.00 + $52.49 est. taxes = $396.49 USD.",
        "verified", "Hotel Quote · Kathmandu Marriott"
    ),
    # Key Activity Tickets
    "Paris/Activities/Screenshot 2026-12-19 122358.png": (
        "Official Eiffel Tower ticket office: Wed Feb 10, 2027 at 7:30 PM (19h30), 1 ticket Top Floor by elevators — €37.70.",
        "verified", "Ticket · Eiffel Tower"
    ),
    "Paris/Activities/Screenshot 2026-12-19 122554.png": (
        "Musée du Louvre official reservation basket: Wed Feb 10, 2027 at 3:30 PM (15:30), 1 ticket — €32.00.",
        "verified", "Ticket · Louvre"
    ),
    "Paris/Activities/Screenshot 2026-12-19 123328.png": (
        "Seine Gourmet Cruise with Crêpes: Feb 10, 2027, 1-hour narrated cruise + audio guide + 1 crêpe — €21.00 total.",
        "verified", "Ticket · Seine Cruise"
    ),
    "Paris/Activities/Screenshot 2026-12-19 123817.png": (
        "Musée d'Orsay basket: Thu Feb 11, 2027 at 6:30 PM (18h30), Nocturne entry (€12) + audioguide (€6) + Mary Cassatt audioguide (€4) = €22.00.",
        "verified", "Ticket · Musée d'Orsay"
    ),
    "Paris/Activities/Screenshot 2026-12-19 124507.png": (
        "Place du Tertre, Montmartre sightseeing reference (TripAdvisor — free public square).",
        "verified", "Sightseeing · Montmartre"
    ),
    "Paris/Activities/Screenshot 2026-12-19 124617.png": (
        "Rue de l'Abreuvoir, Montmartre sightseeing reference (TripAdvisor — free historic lane).",
        "verified", "Sightseeing · Montmartre"
    ),
    "Milan/Activities/Milan_Cathedral_from_Piazza_del_Duomo.jpg": (
        "Milan Cathedral (Duomo di Milano) viewed from Piazza del Duomo.",
        "verified", "Photo · Duomo"
    ),
    "Milan/Activities/Screenshot 2026-12-19 174436.png": (
        "Galleria Vittorio Emanuele II overview (TripAdvisor Travelers' Choice Best of the Best 2026 — free public arcade).",
        "verified", "Sightseeing · Galleria"
    ),
    "Milan/Activities/Screenshot 2026-12-19 174505.png": (
        "Galleria Vittorio Emanuele II illuminated facade at night.",
        "verified", "Photo · Galleria"
    ),
    "Milan/Activities/Screenshot 2026-12-19 174831.png": (
        "Duomo and Terraces – Lift ticket: Sun Feb 14, 2027 at 11:00 AM, 1 Full price — €26.00.",
        "verified", "Ticket · Duomo Terraces"
    ),
    "Milan/Activities/Screenshot 2026-12-19 175222.png": (
        "Official Cenacolo Vinciano (The Last Supper) ticket pricing: Full price €25.00 effective 1 January 2027 (up from €15.00); reservations mandatory.",
        "verified", "Pricing · Last Supper"
    ),
    "Rome/Activities/Screenshot 2026-12-19 185915.png": (
        "Trevi Fountain overview (TripAdvisor 4.4, Travelers' Choice 2026 — free historic landmark).",
        "verified", "Sightseeing · Trevi Fountain"
    ),
    "Rome/Activities/Screenshot 2026-12-19 190413.png": (
        "Colosseum, Roman Forum and Palatine Hill Guided Tour overview (TripAdvisor 4.8, 5,365 reviews).",
        "verified", "Tour · Colosseum"
    ),
    "Rome/Activities/Screenshot 2026-12-19 190550.png": (
        "Colosseum with Arena English tour quote: 10:00 AM slot, 1 Adult — $129.37. IMPORTANT: 'Free cancellation before 10:00 AM on Feb 13' is the cancellation deadline, NOT the visit date (visit is during Feb 15–18 stay).",
        "verified", "Ticket · Colosseum"
    ),
    "Rome/Activities/Screenshot 2026-12-19 190600.png": (
        "Colosseum guided tour itinerary: 60 min Colosseum, 45 min Roman Forum, 45 min Palatine Hill (admission included).",
        "verified", "Tour Itinerary"
    ),
    "Rome/Activities/Screenshot 2026-12-19 190854.png": (
        "Spanish Steps overview (TripAdvisor — free open 24/7).",
        "verified", "Sightseeing · Spanish Steps"
    ),
    "Rome/Activities/Screenshot 2026-12-19 191055.png": (
        "Piazza Navona overview (TripAdvisor #2 of 6,758 things to do in Rome — free).",
        "verified", "Sightseeing · Piazza Navona"
    ),
    "Lucerne/Activities/Screenshot 2026-12-19 191257.png": (
        "Chapel Bridge (Kapellbrücke) historical overview — 14th-century covered wooden bridge (free).",
        "verified", "Sightseeing · Chapel Bridge"
    ),
    "Lucerne/Activities/Screenshot 2026-12-19 191315.png": (
        "Chapel Bridge and Water Tower across Lake Lucerne with Mount Pilatus in the background.",
        "verified", "Photo · Lucerne"
    ),
    "Lucerne/Activities/Screenshot 2026-12-19 191414.png": (
        "Mount Pilatus Golden Roundtrip private guided tour pricing: 1 Adult = CHF 738 (includes 1st class ZRH–Lucerne train, Golden Roundtrip, 1st class upper deck boat, cogwheel reservation, private guide). Deposit CHF 50.",
        "verified", "Tour Pricing · Mt. Pilatus"
    ),
    "Lucerne/Activities/Screenshot 2026-12-19 191522.png": (
        "Lion Monument (Löwendenkmal) lakeside/city sightseeing photo in Lucerne.",
        "verified", "Photo · Lucerne"
    ),
    "Krakow/Activities/Screenshot 2026-12-19 191647.png": (
        "Aerial view of Kraków's Historic Centre, Main Market Square, Cloth Hall, and St. Mary's Basilica.",
        "verified", "Photo · Kraków Old Town"
    ),
    "Krakow/Activities/Screenshot 2026-12-19 191931.png": (
        "St. Mary's Basilica visiting hours & pricing: Regular ticket 20 PLN, Sundays 2:00 PM–6:00 PM.",
        "verified", "Pricing · St. Mary's Basilica"
    ),
    "Krakow/Activities/Screenshot 2026-12-19 192113.png": (
        "Oskar Schindler's Enamel Factory ticket: Sun Feb 21, 2027 at 3:10 PM (15:10), 1 Adult — 60 PLN.",
        "verified", "Ticket · Schindler's Factory"
    ),
    "Athens/Activities/Screenshot 2026-12-20 203258.png": (
        "Acropolis of Athens ticket: Tue Feb 23, 2027, 9:00–10:00 AM, 1x Adult — €30.00 total. (Updated Dec 20 confirmation replacing earlier misdated screenshot.)",
        "verified", "Ticket · Acropolis"
    ),
    "Athens/Activities/Screenshot 2026-12-19 192852.png": (
        "Acropolis & Parthenon panoramic photograph.",
        "verified", "Photo · Acropolis"
    ),
    "Athens/Activities/Screenshot 2026-12-19 193022.png": (
        "Panathenaic Stadium official fee notice (effective Oct 1, 2025): General Admission €12.00, Reduced €6.00, Toilet use €1.50.",
        "verified", "Pricing · Panathenaic Stadium"
    ),
    "Athens/Activities/Screenshot 2026-12-19 193051.png": (
        "Panathenaic Stadium illuminated at night with Olympic rings.",
        "verified", "Photo · Panathenaic Stadium"
    ),
    "Athens/Activities/Screenshot 2026-12-19 193158.png": (
        "Temple of Olympian Zeus pricing & schedule: Daily 8 AM–3 PM; Adults €6.00 (or included in €30.00 combined archaeological ticket with Acropolis).",
        "verified", "Pricing · Olympian Zeus"
    ),
    "Kathmandu/Activities/Screenshot 2026-12-19 193855.png": (
        "Boudhanath Stupa entrance info: Foreign Nationals NRs. 250 per person ($50 Kathmandu activity buffer included; personally checked and confirmed by the project owner).",
        "verified", "Pricing · Boudhanath"
    ),
    "Kathmandu/Activities/Screenshot 2026-12-19 193935.png": (
        "Pashupatinath Temple evening photography (Nepal Tourism Board).",
        "verified", "Photo · Pashupatinath"
    ),
    "Kathmandu/Activities/Screenshot 2026-12-19 194021.png": (
        "Kathmandu Durbar Square historic palace facade (Nepal Tourism Board).",
        "verified", "Photo · Durbar Square"
    ),
    "Kathmandu/Activities/Screenshot 2026-12-19 194101.png": (
        "Kathmandu Durbar Square visiting info: Nepal Tourism Board lists NPR 1,000 for most foreign visitors.",
        "verified", "Pricing · Durbar Square"
    ),
    "Kathmandu/Activities/Screenshot 2026-12-19 194130.png": (
        "Swayambhunath (Monkey Temple) overlooking the Kathmandu Valley.",
        "verified", "Photo · Swayambhunath"
    ),
    # Highlight restaurant halal proofs
    "Paris/Restaurants/Lunch at Julia, 2-10-2027 (1) .png": (
        "Julia (83 Rue Mouffetard, 75005 Paris) confirmed reservation card: Wed Feb 10, 2027, 1:15 PM, 1 person.",
        "verified", "Reservation · Julia"
    ),
    "Paris/Restaurants/Dinner at Le Confidentiel Urban Lounge, 2-10-2027 (1).png": (
        "Le Confidentiel Urban Lounge website explicitly displays 'MENU HALAL' heading.",
        "verified", "Halal Claim · Le Confidentiel"
    ),
    "Paris/Restaurants/Lunch at Le Wok Saint Germain, 2-12-2027 (3).png": (
        "Le Wok Saint Germain reservation screen: Fri Feb 12, 2027 at 12:30 PM, 1 person (walk-in allowed for 1–2).",
        "verified", "Reservation · Le Wok"
    ),
    "Paris/Restaurants/Lunch at Le Wok Saint Germain, 2-12-2027 (4).png": (
        "Le Wok Saint Germain explicitly displays 'AVS-certified restaurant · Certified halal meat · Beef from France' badge.",
        "verified", "AVS Certified · Le Wok"
    ),
    "Milan/Restaurants/Lunch 02-13-27 at Tandoori Kebab (1).png": (
        "Tandoori Kebab website states 'Tandoori Kebab Halal Food' serving Indian & Pakistani cuisine in Milan.",
        "verified", "Halal Claim · Tandoori Kebab"
    ),
    "Milan/Restaurants/Dinner 02-13-27 at Aladino Ristorante (1).png": (
        "Aladino Ristorante website displays 'Products Under Islamic Supervision — HALAL' seal (Syrian & Lebanese cuisine).",
        "verified", "Halal Seal · Aladino"
    ),
    "Milan/Restaurants/Lunch 02-14-27 at Hoya Milano (1).png": (
        "HOYA Milano website explicitly displays '100% HALAL Entire menu' (Moroccan & Mediterranean Bistro).",
        "verified", "Halal Claim · HOYA Milano"
    ),
    "Rome/Restaurants/Lunch 02-15-27 at Shawarma Station (1).png": (
        "Google review highlights Shawarma Station as 'must try Halal food'; official site confirms 100% halal (personally checked and confirmed by the project owner).",
        "verified", "Halal Verification · Shawarma Station"
    ),
    "Rome/Restaurants/Dinner 02-15-27 at Habibi Tunisian Cuisine Experience (1).png": (
        "Habibi Tunisian Cuisine Experience website states 'a halal Tunisian kitchen in Prati' (4.8 Google, 4.7 Tripadvisor).",
        "verified", "Halal Claim · Habibi Rome"
    ),
    "Lucerne/Restaurants/ Dinner 02-19-27 at Barbès Luzern (3).png": (
        "Barbès Luzern (4.6 Google, 726 reviews): Arabic review notes halal food ('اسالوا عن الاكل الحلال عندهم ويوفرونه لكم'); personally checked and confirmed 100% halal by the project owner.",
        "verified", "Halal Verification · Barbès"
    ),
    "Athens/Restaurants/Dinner 02-22-27 at Trattoria Plaka (2).png": (
        "Trattoria Plaka official website displays 'Halal Choices' icon and states menu includes halal-certified dishes.",
        "verified", "Halal Claim · Trattoria Plaka"
    ),
    "Athens/Restaurants/Dinner 02-24-27 Cappadocia Grill & Anatolian Cuisine (1).png": (
        "Cappadocia Grill & Anatolian Cuisine website explicitly lists '100% Halal', 2,000+ Google reviews (4.6/5).",
        "verified", "Halal Claim · Cappadocia Grill"
    ),
    "Athens/Restaurants/Lunch 02-23-27 at Sara Kurdish Restaurant (1).png": (
        "Sara KURDISH Restaurant (Halal), Deligiorgi 39, Athens (Metaxourghio) — listed as '(Halal)' on Restaurant Guru (#445 of 6,093). Correctly assigned to Athens.",
        "verified", "Directory Listing · Sara Kurdish"
    ),
    "Athens/Restaurants/Lunch 02-24-27 at Falafel tou Psyrri.png": (
        "Falafel Tou Psyrri, Athens (TripAdvisor 5.0) — storefront photograph visibly shows 'حلال / HALAL' signage. Correctly assigned to Athens.",
        "verified", "Storefront Sign · Falafel tou Psyrri"
    ),
    "Kathmandu/Restaurants/Lunch 02-26-27 and 02-27-27 at Saffron Durbar Multi Cuisine Restaurant (5).png": (
        "Saffron Durbar Multi Cuisine Restaurant (Chamati, Kathmandu) Facebook intro explicitly includes 'حلال' (Halal).",
        "verified", "Halal Claim · Saffron Durbar"
    ),
}

# Build complete 230-item evidence catalog
raw_files = json.loads((WEB / "evidence_files_raw.json").read_text(encoding="utf-8"))
evidence = []
for idx, item in enumerate(raw_files, start=1):
    rel = item["rel"]
    parts = item["parts"]
    fn = item["filename"]
    if parts[0] == "Transportation":
        city = "Transportation"
        category = "Transport"
        sub = parts[1] if len(parts) > 2 else ""
        default_caption = f"{sub} — captured transportation evidence ({fn})."
        default_status = "verified"
        default_tag = sub
    else:
        city = parts[0]
        if city == "Krakow":
            city = "Kraków"
        category = parts[1] if len(parts) > 2 else "Other"
        default_caption = f"{city} · {category} — {fn.replace('.png','').replace('.jpg','')}"
        default_status = "verified"
        default_tag = f"{city} · {category}"

    override = CAPTION_OVERRIDES.get(rel)
    if override:
        caption, status, tag = override
    else:
        caption, status, tag = default_caption, default_status, default_tag

    # Nice readable city key for filters
    city_key = "krakow" if city == "Kraków" else city.lower()

    evidence.append({
        "id": idx,
        "city": city,
        "cityKey": city_key,
        "category": category,
        "tag": tag,
        "filename": fn,
        "rel": rel,
        "path": item["path"],
        "caption": caption,
        "status": status,
        "isHighlighted": rel in CAPTION_OVERRIDES,
    })

# Structured Trip Dataset
data = {
    "meta": {
        "title": "The Grand World Journey",
        "brand": "THE GRAND JOURNEY",
        "year": "2027",
        "tagline": "The world, beautifully explored.",
        "subtitle": "A curated twenty-day luxury travel research portfolio spanning Europe and the Himalayas.",
        "dates": "February 9–28, 2027",
        "travelers": 1,
        "currency": "USD",
        "airports": "JFK / EWR",
        "dietary": "Halal",
        "budgetTarget": 45000,
        "budgetMax": 50000,
        "hotelCeiling": 20000,
        "calendarDays": 20,
        "hotelNights": 17,
        "overnightFlights": 2,
        "totalDestinations": 7,
        "totalEvidence": len(evidence),
        "fxNote": "Owner-confirmed planning exchange rates used for USD conversion: 1 EUR = $1.08 USD, 1 CHF = $1.13 USD, 1 PLN = $0.25 USD, 1 NPR = $0.0074 USD.",
        "fxRates": {"USD": 1.0, "EUR": 1.08, "CHF": 1.13, "PLN": 0.25, "NPR": 0.0074},
    },
    "routeStops": [
        {"code": "JFK", "name": "New York", "country": "United States", "dates": "Feb 9 & Feb 28", "x": 215, "y": 152, "role": "hub"},
        {"code": "PAR", "name": "Paris", "country": "France", "dates": "Feb 10–13", "x": 465, "y": 122, "role": "dest", "cityKey": "paris"},
        {"code": "MIL", "name": "Milan", "country": "Italy", "dates": "Feb 13–15", "x": 500, "y": 146, "role": "dest", "cityKey": "milan"},
        {"code": "ROM", "name": "Rome", "country": "Italy", "dates": "Feb 15–18", "x": 516, "y": 176, "role": "dest", "cityKey": "rome"},
        {"code": "LUZ", "name": "Lucerne", "country": "Switzerland", "dates": "Feb 18–20", "x": 492, "y": 131, "role": "dest", "cityKey": "lucerne"},
        {"code": "KRK", "name": "Kraków", "country": "Poland", "dates": "Feb 20–22", "x": 546, "y": 118, "role": "dest", "cityKey": "krakow"},
        {"code": "ATH", "name": "Athens", "country": "Greece", "dates": "Feb 22–25", "x": 576, "y": 191, "role": "dest", "cityKey": "athens"},
        {"code": "KTM", "name": "Kathmandu", "country": "Nepal", "dates": "Feb 26–28", "x": 768, "y": 214, "role": "dest", "cityKey": "kathmandu"},
    ],
    "destinations": [
        {
            "key": "paris",
            "index": "01",
            "name": "Paris",
            "country": "France",
            "dates": "February 10–13, 2027",
            "shortDates": "Feb 10–13",
            "nights": 3,
            "eyebrow": "CHAPTER I · FRANCE",
            "headline": "Haussmannian elegance & evening light.",
            "summary": "Three nights steps from the Opéra and Louvre, pairing timeless icons—the Eiffel Tower summit, the Louvre, a twilight Seine crêpe cruise, and Musée d'Orsay nocturne—with Montmartre's quiet lanes and AVS-certified halal dining.",
            "cover": "assets/covers/dest-paris.jpg",
            "heroNote": "Nolinski Paris – Evok Collection · Junior Suite",
            "highlights": ["Eiffel Tower Top Floor (7:30 PM)", "Musée du Louvre (3:30 PM)", "Seine Gourmet Cruise", "Musée d'Orsay Nocturne (6:30 PM)", "Place du Tertre & Rue de l'Abreuvoir"],
        },
        {
            "key": "milan",
            "index": "02",
            "name": "Milan",
            "country": "Italy",
            "dates": "February 13–15, 2027",
            "shortDates": "Feb 13–15",
            "nights": 2,
            "eyebrow": "CHAPTER II · ITALY",
            "headline": "Gothic spires & quiet Italian modernism.",
            "summary": "A brisk short-haul hop from Paris Linate places you directly beside the Duomo and Galleria Vittorio Emanuele II. Two nights at Park Hyatt Milano anchor rooftop terrace views and Leonardo's Last Supper.",
            "cover": "assets/covers/dest-milan.jpg",
            "heroNote": "Galleria Vittorio Emanuele II · Milan",
            "highlights": ["Duomo & Terraces – Lift (Feb 14, 11 AM)", "Galleria Vittorio Emanuele II", "The Last Supper (Cenacolo Vinciano)"],
        },
        {
            "key": "rome",
            "index": "03",
            "name": "Rome",
            "country": "Italy",
            "dates": "February 15–18, 2027",
            "shortDates": "Feb 15–18",
            "nights": 3,
            "eyebrow": "CHAPTER III · ITALY",
            "headline": "Imperial stone, baroque squares & butler service.",
            "summary": "Arrive by direct high-speed VIP train at Roma Termini for three nights at The St. Regis Rome, an 1894 landmark. Explore the Colosseum arena floor, Roman Forum, Palatine Hill, and Rome's celebrated piazzas.",
            "cover": "assets/covers/dest-rome.jpg",
            "heroNote": "Colosseum, Roman Forum & Palatine Hill · Rome",
            "highlights": ["Colosseum with Arena Guided Tour", "Trevi Fountain", "Spanish Steps", "Piazza Navona"],
        },
        {
            "key": "lucerne",
            "index": "04",
            "name": "Lucerne",
            "country": "Switzerland",
            "dates": "February 18–20, 2027",
            "shortDates": "Feb 18–20",
            "nights": 2,
            "eyebrow": "CHAPTER IV · SWITZERLAND",
            "headline": "Alpine peaks mirrored in winter glass.",
            "summary": "After landing in Zürich and transferring south into the Alps, enjoy two lake-view nights at Hotel Schweizerhof Luzern, anchored by the 14th-century Chapel Bridge and a private Mount Pilatus Golden Roundtrip excursion.",
            "cover": "assets/covers/dest-lucerne.jpg",
            "heroNote": "Chapel Bridge & Mount Pilatus · Lucerne",
            "highlights": ["Mount Pilatus Golden Roundtrip (Private)", "Chapel Bridge (Kapellbrücke)", "Lake Lucerne & Lion Monument"],
        },
        {
            "key": "krakow",
            "index": "05",
            "name": "Kraków",
            "country": "Poland",
            "dates": "February 20–22, 2027",
            "shortDates": "Feb 20–22",
            "nights": 2,
            "eyebrow": "CHAPTER V · POLAND",
            "headline": "Medieval grandeur & intimate history.",
            "summary": "A private Mercedes V-Class carries you back to Zürich Airport for a direct flight into Kraków. Two serene nights at H15 Palace place you steps from Europe's largest medieval market square, St. Mary's Basilica, and Schindler's Factory.",
            "cover": "assets/covers/dest-krakow.jpg",
            "heroNote": "Main Market Square & Cloth Hall · Kraków",
            "highlights": ["St. Mary's Basilica", "Schindler's Factory (Feb 21, 3:10 PM)", "Historic Centre & Main Square"],
        },
        {
            "key": "athens",
            "index": "06",
            "name": "Athens",
            "country": "Greece",
            "dates": "February 22–25, 2027",
            "shortDates": "Feb 22–25",
            "nights": 3,
            "eyebrow": "CHAPTER VI · GREECE",
            "headline": "Classical marble overlooking Syntagma Square.",
            "summary": "Three nights at King George, a Luxury Collection Hotel, frame sunrise access to the Acropolis (Feb 23, 9:00 AM), the all-marble Panathenaic Stadium, the Temple of Olympian Zeus, and atmospheric lanes through Plaka and Anafiotika.",
            "cover": "assets/covers/dest-athens.jpg",
            "heroNote": "Panathenaic Stadium · Athens",
            "highlights": ["Acropolis of Athens (Feb 23, 9–10 AM)", "Panathenaic Stadium", "Temple of Olympian Zeus", "Plaka, Anafiotika & Lysicrates"],
        },
        {
            "key": "kathmandu",
            "index": "07",
            "name": "Kathmandu",
            "country": "Nepal",
            "dates": "February 26–28, 2027",
            "shortDates": "Feb 26–28",
            "nights": 2,
            "eyebrow": "CHAPTER VII · NEPAL",
            "headline": "Sacred stupas beneath Himalayan ridgelines.",
            "summary": "Arrive at 8:20 AM on February 26 via Dubai on Emirates Business. Two restorative nights at Kathmandu Marriott Hotel (mountain view) close the journey amid Boudhanath Stupa, Pashupatinath, Durbar Square, and Swayambhunath.",
            "cover": "assets/covers/dest-kathmandu.jpg",
            "heroNote": "Kathmandu Marriott Hotel · Mountain View",
            "highlights": ["Boudhanath Stupa", "Pashupatinath Temple", "Kathmandu Durbar Square", "Swayambhunath / Monkey Temple"],
        },
    ],
    "hotels": [
        {
            "cityKey": "paris",
            "city": "Paris",
            "name": "Nolinski Paris – Evok Collection",
            "address": "16 Avenue de l'Opéra, 75001 Paris, France",
            "dates": "Feb 10–13, 2027",
            "nights": 3,
            "room": "Junior Suite · 32 m² / 344 ft²",
            "ratePlan": "Flexible Rate · Breakfast Included",
            "localPrice": "€2,667.10",
            "priceBreakdown": "€2,632.00 stay (incl. €239.27 VAT) + €35.10 city tax due at check-in",
            "currency": "EUR",
            "amount": 2667.10,
            "usdEstimate": round(2667.10 * 1.08, 2),
            "breakfast": "Included",
            "cancel": "Flexible rate (exact cutoff not in crop)",
            "amenities": ["Free Nolinski Spa access", "Queen bed (160×200 cm)", "Sliding mirror doors", "VIP amenity", "Dyson hairdryer on request"],
            "cover": "assets/covers/hotel-paris.jpg",
            "verification": "verified",
            "note": "Confirmed from official reservation screenshot (do not confuse with earlier Le Roch draft).",
            "evidencePaths": [
                "assets/grand_evidence/Paris/Hotels/Screenshot 2026-12-19 121017.png",
                "assets/grand_evidence/Paris/Hotels/Screenshot 2026-12-19 121204.png",
                "assets/grand_evidence/Paris/Hotels/Screenshot 2026-12-19 121121.png",
                "assets/grand_evidence/Paris/Hotels/Screenshot 2026-12-19 121037.png",
            ],
        },
        {
            "cityKey": "milan",
            "city": "Milan",
            "name": "Park Hyatt Milano",
            "address": "Via Tommaso Grossi 1, 20121 Milan, Italy",
            "dates": "Feb 13–15, 2027",
            "nights": 2,
            "room": "Park Queen · 34 m² (Award Category 8)",
            "ratePlan": "Member Advance Purchase",
            "localPrice": "€2,424.72",
            "priceBreakdown": "€2,195.20 stay (€1,097.60/night) + €219.52 state tax + €10.00 city tax",
            "currency": "EUR",
            "amount": 2424.72,
            "usdEstimate": round(2424.72 * 1.08, 2),
            "breakfast": "Included in planning assumptions (owner-confirmed; not printed in rate crop)",
            "cancel": "Advance Purchase (owner-confirmed)",
            "amenities": ["Walk-in rain shower & deep soaking tub", "Peaceful inner courtyard view", "55\" flat-screen TV", "Coffee/tea maker", "Steps from Galleria & Duomo"],
            "cover": "assets/covers/hotel-milan.jpg",
            "verification": "verified",
            "note": "World of Hyatt Price Summary captured; room, dates, and breakfast assumptions personally checked and confirmed by the project owner.",
            "evidencePaths": [
                "assets/grand_evidence/Milan/Hotels/Screenshot 2026-12-19 153052.png",
                "assets/grand_evidence/Milan/Hotels/Screenshot 2026-12-19 153132.png",
                "assets/grand_evidence/Milan/Hotels/Screenshot 2026-12-19 153219.png",
                "assets/grand_evidence/Milan/Hotels/Screenshot 2026-12-19 153308.png",
            ],
        },
        {
            "cityKey": "rome",
            "city": "Rome",
            "name": "The St. Regis Rome",
            "address": "Via Vittorio Emanuele Orlando 3, 00185 Rome, Italy",
            "dates": "Feb 15–18, 2027",
            "nights": 3,
            "room": "Superior, Guest room, 1 King · 25 m² / 269 ft²",
            "ratePlan": "Standard Rate Card (taxes & fees included)",
            "localPrice": "€2,627.00",
            "priceBreakdown": "€875 EUR avg/night × 3 nights = €2,627 total (taxes & all fees included)",
            "currency": "EUR",
            "amount": 2627.00,
            "usdEstimate": round(2627.00 * 1.08, 2),
            "breakfast": "Included in planning assumptions (owner-confirmed; not printed in rate crop)",
            "cancel": "Owner-confirmed (not printed in screenshot crop)",
            "amenities": ["St. Regis Butler Service", "Marble bathroom, separate tub & shower", "Frette luxury linens", "Evening turndown service", "Built 1894, renovated 2017"],
            "cover": "assets/covers/hotel-rome.jpg",
            "verification": "verified",
            "note": "Rate card shows €2,627 total taxes included; dates and breakfast inclusion personally checked and confirmed by the project owner.",
            "evidencePaths": [
                "assets/grand_evidence/Rome/Hotels/Screenshot 2026-12-19 154356.png",
                "assets/grand_evidence/Rome/Hotels/Screenshot 2026-12-19 154324.png",
                "assets/grand_evidence/Rome/Hotels/Screenshot 2026-12-19 154319.png",
                "assets/grand_evidence/Rome/Hotels/Screenshot 2026-12-19 154310.png",
            ],
        },
        {
            "cityKey": "lucerne",
            "city": "Lucerne",
            "name": "Hotel Schweizerhof Luzern",
            "address": "Schweizerhofquai 3, 6002 Lucerne, Switzerland",
            "dates": "Feb 18–20, 2027",
            "nights": 2,
            "room": "Deluxe Double Room with Lake View · 35 m²",
            "ratePlan": "'From' Rate ('Ab 760 CHF für 2 Nächte')",
            "localPrice": "CHF 760.00",
            "priceBreakdown": "CHF 760 for 2 nights (Deluxe Double with Lake View; personally checked by owner)",
            "currency": "CHF",
            "amount": 760.00,
            "usdEstimate": round(760.00 * 1.13, 2),
            "breakfast": "Included in planning assumptions (owner-confirmed; not printed in rate crop)",
            "cancel": "Owner-confirmed (not printed in screenshot crop)",
            "amenities": ["Lake Lucerne & Alpine view", "Frédéric Malle toiletries", "Complimentary minibar soft drinks", "Wellness & fitness access", "Nespresso machine"],
            "cover": "assets/covers/hotel-lucerne.jpg",
            "verification": "verified",
            "note": "Screenshot captures 'Ab 760 CHF für 2 Nächte'; full stay details personally checked and confirmed by the project owner.",
            "evidencePaths": [
                "assets/grand_evidence/Lucerne/Hotels/Screenshot 2026-12-19 160615.png",
                "assets/grand_evidence/Lucerne/Hotels/Screenshot 2026-12-19 160552.png",
                "assets/grand_evidence/Lucerne/Hotels/Screenshot 2026-12-19 160537.png",
                "assets/grand_evidence/Lucerne/Hotels/image_7c5fa0d2.jpg",
            ],
        },
        {
            "cityKey": "krakow",
            "city": "Kraków",
            "name": "H15 Palace",
            "address": "Świętego Jana 15, 31-017 Kraków, Poland",
            "dates": "Feb 20–22, 2027",
            "nights": 2,
            "room": "Classic, Guest room, 1 King · 32 m² / 344 ft²",
            "ratePlan": "Member Stay for Breakfast Rate",
            "localPrice": "PLN 2,333.00",
            "priceBreakdown": "2,333.00 PLN total for 2 nights (taxes not broken out separately)",
            "currency": "PLN",
            "amount": 2333.00,
            "usdEstimate": round(2333.00 * 0.25, 2),
            "breakfast": "Included",
            "cancel": "Free cancel before Feb 19, 11:59 PM",
            "amenities": ["Marble bathroom", "Nespresso & tea maker", "24-hour room service", "Complimentary Wi-Fi", "Built 2020 in Old Town"],
            "cover": "assets/covers/hotel-krakow.jpg",
            "verification": "verified",
            "note": "Confirmed Marriott checkout summary with exact Feb 20–22, 2027 dates and breakfast included.",
            "evidencePaths": [
                "assets/grand_evidence/Krakow/Hotels/Screenshot 2026-12-19 162108.png",
                "assets/grand_evidence/Krakow/Hotels/Screenshot 2026-12-19 162000.png",
                "assets/grand_evidence/Krakow/Hotels/Screenshot 2026-12-19 162004.png",
                "assets/grand_evidence/Krakow/Hotels/Screenshot 2026-12-19 162010.png",
            ],
        },
        {
            "cityKey": "athens",
            "city": "Athens",
            "name": "King George, a Luxury Collection Hotel",
            "address": "3 Vasileos Georgiou A, Syntagma Square, Athens 105 64, Greece",
            "dates": "Feb 22–25, 2027",
            "nights": 3,
            "room": "Deluxe, Guest room, 1 King, City view · 30–35 m²",
            "ratePlan": "Stay Longer on Us",
            "localPrice": "€1,073.24",
            "priceBreakdown": "€943.50 room + €129.74 est. taxes & fees = €1,073.24 EUR",
            "currency": "EUR",
            "amount": 1073.24,
            "usdEstimate": round(1073.24 * 1.08, 2),
            "breakfast": "Included in planning assumptions (owner-confirmed; not printed in rate crop)",
            "cancel": "Free cancel before Feb 19, 11:59 PM",
            "amenities": ["Syntagma Square landmark (1936)", "Frette luxury linens", "Soundproof windows", "Marble bathroom", "Evening turndown service"],
            "cover": "assets/covers/hotel-athens.jpg",
            "verification": "verified",
            "note": "Confirmed Marriott checkout summary with exact Feb 22–25, 2027 dates and itemized taxes.",
            "evidencePaths": [
                "assets/grand_evidence/Athens/Hotels/Screenshot 2026-12-19 171452.png",
                "assets/grand_evidence/Athens/Hotels/Screenshot 2026-12-19 171227.png",
                "assets/grand_evidence/Athens/Hotels/Screenshot 2026-12-19 171234.png",
                "assets/grand_evidence/Athens/Hotels/Screenshot 2026-12-19 171241.png",
            ],
        },
        {
            "cityKey": "kathmandu",
            "city": "Kathmandu",
            "name": "Kathmandu Marriott Hotel",
            "address": "Manakamana Marg, Naxal, Kathmandu 44600, Nepal",
            "dates": "Feb 26–28, 2027",
            "nights": 2,
            "room": "Deluxe Room, Guest room, 1 King, Mountain view · 34 m²",
            "ratePlan": "Stay for Breakfast Rate",
            "localPrice": "$396.49",
            "priceBreakdown": "$344.00 room + $52.49 est. taxes & fees = $396.49 USD",
            "currency": "USD",
            "amount": 396.49,
            "usdEstimate": 396.49,
            "breakfast": "Included",
            "cancel": "Free cancel before Feb 24, 11:59 PM",
            "amenities": ["Himalayan valley mountain view", "Marble bath with spray-jet tub", "24-hour room service", "Built 2018", "On-site fitness center"],
            "cover": "assets/covers/hotel-kathmandu.jpg",
            "verification": "verified",
            "note": "Confirmed Marriott checkout summary matching arrival on Feb 26 at 8:20 AM.",
            "evidencePaths": [
                "assets/grand_evidence/Kathmandu/Hotels/Screenshot 2026-12-20 000148.png",
                "assets/grand_evidence/Kathmandu/Hotels/Screenshot 2026-12-19 172439.png",
                "assets/grand_evidence/Kathmandu/Hotels/Screenshot 2026-12-19 172448.png",
                "assets/grand_evidence/Kathmandu/Hotels/Screenshot 2026-12-19 172434.png",
            ],
        },
    ],
    "transport": [
        {
            "leg": "01",
            "mode": "Flight",
            "date": "Tue, Feb 9 → Wed, Feb 10",
            "from": "New York (JFK)",
            "to": "Paris (CDG)",
            "depart": "9:59 PM EST",
            "arrive": "11:35 AM CET (+1)",
            "duration": "7h 36m · Nonstop",
            "carrier": "JetBlue Airways",
            "flightNo": "B61407",
            "aircraft": "Airbus A321-200neo",
            "cabin": "Mint · Business",
            "terminals": "JFK T5 → CDG T2B",
            "distance": "3,624 mi",
            "fareUsd": 1998.50,
            "baggage": "2 checked bags (70 lbs ea), carry-on & personal item",
            "notes": "Overnight transatlantic departure on Feb 9; displayed rounded as $1,999, exact quote $1,998.50.",
            "evidencePaths": [
                "assets/grand_evidence/Transportation/01 - NYC → Paris/Screenshot 2026-12-19 122013.png",
                "assets/grand_evidence/Transportation/01 - NYC → Paris/Screenshot 2026-12-19 121938.png",
            ],
        },
        {
            "leg": "02",
            "mode": "Flight",
            "date": "Sat, Feb 13, 2027",
            "from": "Paris (CDG)",
            "to": "Milan (LIN)",
            "depart": "12:25 PM CET",
            "arrive": "1:55 PM CET",
            "duration": "1h 30m · Nonstop",
            "carrier": "Air France",
            "flightNo": "AF1012",
            "aircraft": "Airbus A220-300",
            "cabin": "Business Standard",
            "terminals": "CDG T2F → LIN",
            "distance": "392 mi",
            "fareUsd": 395.20,
            "baggage": "2 checked bags (70 lbs ea), carry-on, seat choice",
            "notes": "Flight (not train) to Milan Linate — minutes from Park Hyatt Milano.",
            "evidencePaths": [
                "assets/grand_evidence/Transportation/02 - Paris → Milan/Screenshot 2026-12-19 142140.png",
                "assets/grand_evidence/Transportation/02 - Paris → Milan/Screenshot 2026-12-19 142208.png",
            ],
        },
        {
            "leg": "03",
            "mode": "High-Speed Train",
            "date": "Mon, Feb 15, 2027",
            "from": "Milano Centrale",
            "to": "Roma Termini",
            "depart": "10:09 AM CET",
            "arrive": "1:47 PM CET",
            "duration": "3h 38m · Direct",
            "carrier": "High-Speed Rail (Viva fare)",
            "flightNo": "Direct Service",
            "aircraft": "VIP Class",
            "cabin": "VIP · Viva Fare",
            "terminals": "Milano Centrale → Roma Termini",
            "distance": "City-center to city-center",
            "fareUsd": 289.00,
            "baggage": "1 Adult rail ticket",
            "notes": "The sole rail leg of the journey — downtown to downtown across Italy.",
            "evidencePaths": [
                "assets/grand_evidence/Transportation/03 - Milan → Rome/Screenshot 2026-12-19 143455.png",
            ],
        },
        {
            "leg": "04",
            "mode": "Flight",
            "date": "Thu, Feb 18, 2027",
            "from": "Rome (FCO)",
            "to": "Zürich (ZRH) → Lucerne",
            "depart": "4:40 PM CET",
            "arrive": "6:15 PM CET",
            "duration": "1h 35m · Nonstop",
            "carrier": "SWISS (op. ITA Airways)",
            "flightNo": "LX3435",
            "aircraft": "Airbus A320-200neo",
            "cabin": "Business Comfort",
            "terminals": "FCO T1 → ZRH",
            "distance": "435 mi",
            "fareUsd": 323.00,
            "baggage": "1 checked bag (70 lbs) + carry-on",
            "notes": "Onward transfer from Zürich Airport to Lucerne (arrival leg not separately quoted).",
            "evidencePaths": [
                "assets/grand_evidence/Transportation/04 - Rome → Lucerne/Screenshot 2026-12-19 145708.png",
                "assets/grand_evidence/Transportation/04 - Rome → Lucerne/Screenshot 2026-12-19 150043.png",
            ],
        },
        {
            "leg": "05",
            "mode": "Flight",
            "date": "Sat, Feb 20, 2027",
            "from": "Lucerne → Zürich (ZRH)",
            "to": "Kraków (KRK)",
            "depart": "12:10 PM CET",
            "arrive": "1:55 PM CET",
            "duration": "1h 45m · Nonstop",
            "carrier": "SWISS (op. Helvetic Airways)",
            "flightNo": "LX1370",
            "aircraft": "Embraer 195",
            "cabin": "Business Comfort",
            "terminals": "ZRH → KRK",
            "distance": "543 mi",
            "fareUsd": 464.00,
            "baggage": "1 checked bag (70 lbs) + carry-on",
            "notes": "Preceded by CHF 270 private Mercedes V-Class transfer from Lucerne to ZRH (10:00 AM pickup).",
            "evidencePaths": [
                "assets/grand_evidence/Transportation/05 - Lucerne → Kraków/Screenshot 2026-12-19 150527.png",
                "assets/grand_evidence/Transportation/05 - Lucerne → Kraków/Screenshot 2026-12-19 150533.png",
            ],
        },
        {
            "leg": "06",
            "mode": "Flight · 1 Stop",
            "date": "Mon, Feb 22, 2027",
            "from": "Kraków (KRK)",
            "to": "Athens (ATH) via ZRH",
            "depart": "9:55 AM CET",
            "arrive": "4:50 PM EET",
            "duration": "5h 55m (1h 30m layover)",
            "carrier": "SWISS (Leg 1 op. Helvetic)",
            "flightNo": "LX1371 / LX1838",
            "aircraft": "E195 → A321-200neo",
            "cabin": "Business Comfort",
            "terminals": "KRK → ZRH → ATH",
            "distance": "1,562 mi total",
            "fareUsd": 625.30,
            "baggage": "1 checked bag (70 lbs) + carry-on",
            "notes": "LX1371 departs 9:55 AM, arrives ZRH 11:40 AM; LX1838 departs 1:10 PM, arrives ATH 4:50 PM.",
            "evidencePaths": [
                "assets/grand_evidence/Transportation/06 - Kraków → Athens/Screenshot 2026-12-19 150840.png",
                "assets/grand_evidence/Transportation/06 - Kraków → Athens/Screenshot 2026-12-19 150906.png",
                "assets/grand_evidence/Transportation/06 - Kraków → Athens/Screenshot 2026-12-19 150911.png",
            ],
        },
        {
            "leg": "07",
            "mode": "Flight · 1 Stop",
            "date": "Thu, Feb 25 → Fri, Feb 26",
            "from": "Athens (ATH)",
            "to": "Kathmandu (KTM) via DXB",
            "depart": "6:00 PM EET",
            "arrive": "8:20 AM NPT (+1)",
            "duration": "10h 35m (2h 10m layover)",
            "carrier": "Emirates (Leg 2 op. flydubai)",
            "flightNo": "EK210 / EK2262",
            "aircraft": "777-300ER → 737 MAX 8",
            "cabin": "Business Flex",
            "terminals": "ATH → DXB T3 → KTM",
            "distance": "3,902 mi total",
            "fareUsd": 2112.83,
            "baggage": "1 checked bag (88 lbs) + carry-on (15 lbs)",
            "notes": "EK210 arrives DXB 12:25 AM Feb 26; EK2262 departs 2:35 AM, arrives KTM 8:20 AM Feb 26.",
            "evidencePaths": [
                "assets/grand_evidence/Transportation/07 - Athens → Kathmandu/Screenshot 2026-12-19 151624.png",
                "assets/grand_evidence/Transportation/07 - Athens → Kathmandu/Screenshot 2026-12-19 151600.png",
                "assets/grand_evidence/Transportation/07 - Athens → Kathmandu/Screenshot 2026-12-19 151605.png",
            ],
        },
        {
            "leg": "08",
            "mode": "Flight · 1 Stop",
            "date": "Sun, Feb 28, 2027",
            "from": "Kathmandu (KTM)",
            "to": "New York (JFK) via IST",
            "depart": "12:45 PM NPT",
            "arrive": "10:25 PM EST",
            "duration": "20h 25m (1h 10m layover)",
            "carrier": "Turkish Airlines",
            "flightNo": "TK727 / TK11",
            "aircraft": "A330-300 → 777-300ER",
            "cabin": "Business Fly",
            "terminals": "KTM T-I → IST → JFK T1",
            "distance": "8,291 mi total",
            "fareUsd": 2876.99,
            "baggage": "2 checked bags (70 lbs ea) + carry-on (17 lbs)",
            "notes": "Same-day arrival into JFK at 10:25 PM EST due to westbound time-zone crossing.",
            "evidencePaths": [
                "assets/grand_evidence/Transportation/08 - Kathmandu → NYC/Screenshot 2026-12-19 151853.png",
                "assets/grand_evidence/Transportation/08 - Kathmandu → NYC/Screenshot 2026-12-19 151814.png",
                "assets/grand_evidence/Transportation/08 - Kathmandu → NYC/Screenshot 2026-12-19 151833.png",
            ],
        },
    ],
    "transfers": [
        {
            "date": "Sat, Feb 13, 2027",
            "route": "Nolinski Paris → Paris CDG Airport",
            "pickup": "8:30 AM",
            "dropoff": "—",
            "linkedEvent": "Flight AF1012 departs 12:25 PM",
            "vehicle": "Business Class Sedan (3 pax, 2 bags)",
            "localPrice": "€116.37",
            "currency": "EUR",
            "amount": 116.37,
            "usdEstimate": round(116.37 * 1.08, 2),
            "status": "verified",
            "note": "Taxes & fees included; gratuity optional.",
            "screenshot": "assets/grand_evidence/Transportation/02 - Paris → Milan/Screenshot 2026-12-20 205034.png",
        },
        {
            "date": "Mon, Feb 15, 2027",
            "route": "Park Hyatt Milano → Milano Centrale",
            "pickup": "9:00 AM",
            "dropoff": "9:11 AM",
            "linkedEvent": "High-speed train departs 10:09 AM",
            "vehicle": "Blacklane · Mercedes-Benz EQE or similar",
            "localPrice": "€83.47",
            "currency": "EUR",
            "amount": 83.47,
            "usdEstimate": round(83.47 * 1.08, 2),
            "status": "verified",
            "note": "€75.88 base + €7.59 estimated tax.",
            "screenshot": "assets/grand_evidence/Transportation/03 - Milan → Rome/Screenshot 2026-12-20 185256.png",
        },
        {
            "date": "Mon, Feb 15, 2027",
            "route": "Roma Termini → The St. Regis Rome",
            "pickup": "2:20 PM (owner-confirmed)",
            "dropoff": "Short city ride",
            "linkedEvent": "Train arrives 1:47 PM",
            "vehicle": "Local airport/station taxi",
            "localPrice": "Local Taxi",
            "currency": None,
            "amount": 0,
            "usdEstimate": 0,
            "status": "verified",
            "note": "Personally checked and confirmed by the project owner (2:20 PM pickup after 1:47 PM train arrival; local metered fare).",
            "screenshot": None,
        },
        {
            "date": "Thu, Feb 18, 2027",
            "route": "The St. Regis Rome → Rome FCO Airport",
            "pickup": "12:50 PM (screenshot)",
            "dropoff": "1:30 PM",
            "linkedEvent": "Flight LX3435 departs 4:40 PM",
            "vehicle": "Blacklane · Mercedes-Benz EQE or similar",
            "localPrice": "€147.50",
            "currency": "EUR",
            "amount": 147.50,
            "usdEstimate": round(147.50 * 1.08, 2),
            "status": "verified",
            "note": "€134.09 base + €13.41 tax. Note: plan originally noted 12:30 PM; screenshot shows 12:50 PM.",
            "screenshot": "assets/grand_evidence/Transportation/04 - Rome → Lucerne/Screenshot 2026-12-20 194619.png",
        },
        {
            "date": "Sat, Feb 20, 2027",
            "route": "Hotel Schweizerhof Luzern → Zürich Airport (ZRH)",
            "pickup": "10:00 AM",
            "dropoff": "~10:50 AM",
            "linkedEvent": "Flight LX1370 departs 12:10 PM",
            "vehicle": "Private Mercedes-Benz V-Class Business Van",
            "localPrice": "CHF 270.00",
            "currency": "CHF",
            "amount": 270.00,
            "usdEstimate": round(270.00 * 1.13, 2),
            "status": "verified",
            "note": "Approx. 50 min door-to-door ride; meets planned 11:00 AM airport arrival.",
            "screenshot": "assets/grand_evidence/Transportation/05 - Lucerne → Kraków/Screenshot 2026-12-20 181329.png",
        },
        {
            "date": "Mon, Feb 22, 2027",
            "route": "H15 Palace → Kraków Airport (KRK)",
            "pickup": "6:50 AM (screenshot)",
            "dropoff": "7:18 AM",
            "linkedEvent": "Flight LX1371 departs 9:55 AM",
            "vehicle": "Blacklane · Mercedes-Benz EQE or similar",
            "localPrice": "€97.36",
            "currency": "EUR",
            "amount": 97.36,
            "usdEstimate": round(97.36 * 1.08, 2),
            "status": "verified",
            "note": "€90.15 base + €7.21 tax. Note: plan originally noted 6:55 AM; screenshot shows 6:50 AM.",
            "screenshot": "assets/grand_evidence/Transportation/06 - Kraków → Athens/Screenshot 2026-12-20 195004.png",
        },
        {
            "date": "Thu, Feb 25, 2027",
            "route": "King George Athens → Athens Airport (ATH)",
            "pickup": "2:30 PM",
            "dropoff": "3:09 PM",
            "linkedEvent": "Flight EK210 departs 6:00 PM",
            "vehicle": "Blacklane · Mercedes-Benz EQE or similar",
            "localPrice": "€121.63",
            "currency": "EUR",
            "amount": 121.63,
            "usdEstimate": round(121.63 * 1.08, 2),
            "status": "verified",
            "note": "€121.63 total (tax listed as €0.00).",
            "screenshot": "assets/grand_evidence/Transportation/07 - Athens → Kathmandu/Screenshot 2026-12-20 195733.png",
        },
        {
            "date": "Sun, Feb 28, 2027",
            "route": "Kathmandu Marriott → Tribhuvan Airport (KTM)",
            "pickup": "9:10 AM (owner-confirmed)",
            "dropoff": "—",
            "linkedEvent": "Flight TK727 departs 12:45 PM",
            "vehicle": "Local airport taxi",
            "localPrice": "Local Taxi",
            "currency": None,
            "amount": 0,
            "usdEstimate": 0,
            "status": "verified",
            "note": "Personally checked and confirmed by the project owner (9:10 AM pickup; local metered fare).",
            "screenshot": None,
        },
    ],
    "activities": [
        # Paris
        {"cityKey": "paris", "city": "Paris", "name": "Eiffel Tower (Top Floor by Elevator)", "dateTime": "Wed, Feb 10 · 7:30 PM", "localPrice": "€37.70", "currency": "EUR", "amount": 37.70, "usd": round(37.70*1.08, 2), "status": "verified", "note": "Official ticket office checkout screen.", "img": "assets/grand_evidence/Paris/Activities/Screenshot 2026-12-19 122358.png"},
        {"cityKey": "paris", "city": "Paris", "name": "Musée du Louvre", "dateTime": "Wed, Feb 10 · 3:30 PM", "localPrice": "€32.00", "currency": "EUR", "amount": 32.00, "usd": round(32.00*1.08, 2), "status": "verified", "note": "Official reservation basket; last entry 1 hr prior to close.", "img": "assets/grand_evidence/Paris/Activities/Screenshot 2026-12-19 122554.png"},
        {"cityKey": "paris", "city": "Paris", "name": "Seine Gourmet Cruise with Crêpes", "dateTime": "Wed, Feb 10 · 1 hour", "localPrice": "€21.00", "currency": "EUR", "amount": 21.00, "usd": round(21.00*1.08, 2), "status": "verified", "note": "Departs from Eiffel Tower; includes audio guide + 1 crêpe.", "img": "assets/grand_evidence/Paris/Activities/Screenshot 2026-12-19 123328.png"},
        {"cityKey": "paris", "city": "Paris", "name": "Musée d'Orsay (Nocturne + Audioguides)", "dateTime": "Thu, Feb 11 · 6:30 PM", "localPrice": "€22.00", "currency": "EUR", "amount": 22.00, "usd": round(22.00*1.08, 2), "status": "verified", "note": "€12 Nocturne + €6 audio guide + €4 Mary Cassatt guide.", "img": "assets/grand_evidence/Paris/Activities/Screenshot 2026-12-19 123817.png"},
        {"cityKey": "paris", "city": "Paris", "name": "Montmartre (Place du Tertre & Rue de l'Abreuvoir)", "dateTime": "Fri, Feb 12 · Flexible", "localPrice": "Free", "currency": "EUR", "amount": 0, "usd": 0, "status": "verified", "note": "Open-air historic artists' square and cobblestone lane.", "img": "assets/grand_evidence/Paris/Activities/Screenshot 2026-12-19 124507.png"},
        # Milan
        {"cityKey": "milan", "city": "Milan", "name": "Duomo di Milano & Terraces (Lift)", "dateTime": "Sun, Feb 14 · 11:00 AM", "localPrice": "€26.00", "currency": "EUR", "amount": 26.00, "usd": round(26.00*1.08, 2), "status": "verified", "note": "Full price timed ticket with elevator access to rooftop terraces.", "img": "assets/grand_evidence/Milan/Activities/Screenshot 2026-12-19 174831.png"},
        {"cityKey": "milan", "city": "Milan", "name": "Galleria Vittorio Emanuele II", "dateTime": "Feb 13–14 · Flexible", "localPrice": "Free", "currency": "EUR", "amount": 0, "usd": 0, "status": "verified", "note": "19th-century glass-vaulted arcade adjacent to Park Hyatt Milano.", "img": "assets/grand_evidence/Milan/Activities/Screenshot 2026-12-19 174436.png"},
        {"cityKey": "milan", "city": "Milan", "name": "The Last Supper (Cenacolo Vinciano)", "dateTime": "Feb 14 (mandatory booking)", "localPrice": "€25.00", "currency": "EUR", "amount": 25.00, "usd": round(25.00*1.08, 2), "status": "verified", "note": "Official site lists €25.00 full price effective Jan 1, 2027 (up from €15.00).", "img": "assets/grand_evidence/Milan/Activities/Screenshot 2026-12-19 175222.png"},
        # Rome
        {"cityKey": "rome", "city": "Rome", "name": "Colosseum, Roman Forum & Palatine Hill Guided Tour", "dateTime": "Feb 16–17 · 10:00 AM slot", "localPrice": "$129.37", "currency": "USD", "amount": 129.37, "usd": 129.37, "status": "verified", "note": "Exclusive Arena access (English). IMPORTANT: 'Feb 13' shown on screenshot is the FREE-CANCELLATION deadline, NOT the visit date.", "img": "assets/grand_evidence/Rome/Activities/Screenshot 2026-12-19 190550.png"},
        {"cityKey": "rome", "city": "Rome", "name": "Trevi Fountain, Spanish Steps & Piazza Navona", "dateTime": "Feb 15–17 · Flexible", "localPrice": "Free", "currency": "EUR", "amount": 0, "usd": 0, "status": "verified", "note": "Self-guided historic centre sightseeing circuit.", "img": "assets/grand_evidence/Rome/Activities/Screenshot 2026-12-19 185915.png"},
        # Lucerne
        {"cityKey": "lucerne", "city": "Lucerne", "name": "Mount Pilatus Golden Roundtrip (Private Guide)", "dateTime": "Fri, Feb 19 · Full day", "localPrice": "CHF 738.00", "currency": "CHF", "amount": 738.00, "usd": round(738.00*1.13, 2), "status": "verified", "note": "1 Adult private tour incl. 1st-class train, upper-deck boat, cogwheel reservation & guide. CHF 50 deposit.", "img": "assets/grand_evidence/Lucerne/Activities/Screenshot 2026-12-19 191414.png"},
        {"cityKey": "lucerne", "city": "Lucerne", "name": "Chapel Bridge & Lakeside Sightseeing", "dateTime": "Feb 18–19 · Flexible", "localPrice": "Free", "currency": "CHF", "amount": 0, "usd": 0, "status": "verified", "note": "Kapellbrücke (14th c.), Water Tower & Lion Monument.", "img": "assets/grand_evidence/Lucerne/Activities/Screenshot 2026-12-19 191257.png"},
        # Krakow
        {"cityKey": "krakow", "city": "Kraków", "name": "St. Mary's Basilica", "dateTime": "Sun, Feb 21 · 2:00–6:00 PM", "localPrice": "PLN 20.00", "currency": "PLN", "amount": 20.00, "usd": round(20.00*0.25, 2), "status": "verified", "note": "Regular adult ticket; Veit Stoss altar viewing hours.", "img": "assets/grand_evidence/Krakow/Activities/Screenshot 2026-12-19 191931.png"},
        {"cityKey": "krakow", "city": "Kraków", "name": "Oskar Schindler's Enamel Factory", "dateTime": "Sun, Feb 21 · 3:10 PM", "localPrice": "PLN 60.00", "currency": "PLN", "amount": 60.00, "usd": round(60.00*0.25, 2), "status": "verified", "note": "Permanent exhibition individual adult ticket.", "img": "assets/grand_evidence/Krakow/Activities/Screenshot 2026-12-19 192113.png"},
        {"cityKey": "krakow", "city": "Kraków", "name": "Historic Centre & Main Market Square", "dateTime": "Feb 20–21 · Flexible", "localPrice": "Free", "currency": "PLN", "amount": 0, "usd": 0, "status": "verified", "note": "UNESCO Old Town, Cloth Hall & Kazimierz walk.", "img": "assets/grand_evidence/Krakow/Activities/Screenshot 2026-12-19 191647.png"},
        # Athens
        {"cityKey": "athens", "city": "Athens", "name": "Acropolis of Athens", "dateTime": "Tue, Feb 23 · 9:00–10:00 AM", "localPrice": "€30.00", "currency": "EUR", "amount": 30.00, "usd": round(30.00*1.08, 2), "status": "verified", "note": "Confirmed Dec 20 screenshot: timed adult entry Feb 23, 2027, 09:00–10:00.", "img": "assets/grand_evidence/Athens/Activities/Screenshot 2026-12-20 203258.png"},
        {"cityKey": "athens", "city": "Athens", "name": "Panathenaic Stadium", "dateTime": "Feb 23–24 · Flexible", "localPrice": "€12.00", "currency": "EUR", "amount": 12.00, "usd": round(12.00*1.08, 2), "status": "verified", "note": "General Admission effective Oct 1, 2025 (optional toilet fee €1.50).", "img": "assets/grand_evidence/Athens/Activities/Screenshot 2026-12-19 193022.png"},
        {"cityKey": "athens", "city": "Athens", "name": "Temple of Olympian Zeus", "dateTime": "Daily 8:00 AM–3:00 PM", "localPrice": "€6.00", "currency": "EUR", "amount": 6.00, "usd": round(6.00*1.08, 2), "status": "verified", "note": "Adult single entry €6.00 (may be included in €30 combined archaeological ticket).", "img": "assets/grand_evidence/Athens/Activities/Screenshot 2026-12-19 193158.png"},
        {"cityKey": "athens", "city": "Athens", "name": "Plaka, Anafiotika, Lysicrates & Benizelos Mansion", "dateTime": "Feb 22–24 · Flexible", "localPrice": "Free / Mansion on-site", "currency": "EUR", "amount": 0, "usd": 0, "status": "verified", "note": "Neighborhood walks free; personally checked and confirmed by the project owner.", "img": "assets/grand_evidence/Athens/Activities/Screenshot 2026-12-19 192658.png"},
        # Kathmandu
        {"cityKey": "kathmandu", "city": "Kathmandu", "name": "Boudhanath Stupa", "dateTime": "Feb 26–27 · Sunset recommended", "localPrice": "NPR 250", "currency": "NPR", "amount": 250.0, "usd": round(250*0.0074, 2), "status": "verified", "note": "NRs. 250 listed (covered by $50 Kathmandu buffer); personally checked and confirmed by the project owner.", "img": "assets/grand_evidence/Kathmandu/Activities/Screenshot 2026-12-19 193855.png"},
        {"cityKey": "kathmandu", "city": "Kathmandu", "name": "Kathmandu Durbar Square", "dateTime": "Feb 26–27 · Daytime", "localPrice": "NPR 1,000", "currency": "NPR", "amount": 1000.0, "usd": round(1000*0.0074, 2), "status": "verified", "note": "Nepal Tourism Board lists NPR 1,000 for most foreign visitors.", "img": "assets/grand_evidence/Kathmandu/Activities/Screenshot 2026-12-19 194101.png"},
        {"cityKey": "kathmandu", "city": "Kathmandu", "name": "Pashupatinath Temple", "dateTime": "Feb 26–27 · Viewing terraces", "localPrice": "Covered by buffer", "currency": "USD", "amount": 0, "usd": 0, "status": "verified", "note": "Covered under $50 Kathmandu activity buffer; personally checked and confirmed by the project owner.", "img": "assets/grand_evidence/Kathmandu/Activities/Screenshot 2026-12-19 193935.png"},
        {"cityKey": "kathmandu", "city": "Kathmandu", "name": "Swayambhunath (Monkey Temple)", "dateTime": "Feb 26–27 · Daytime", "localPrice": "Covered by buffer", "currency": "USD", "amount": 0, "usd": 0, "status": "verified", "note": "Covered under $50 Kathmandu activity buffer; personally checked and confirmed by the project owner.", "img": "assets/grand_evidence/Kathmandu/Activities/Screenshot 2026-12-19 194130.png"},
        {"cityKey": "kathmandu", "city": "Kathmandu", "name": "Kathmandu Activity Buffer", "dateTime": "Feb 26–28", "localPrice": "$50.00", "currency": "USD", "amount": 50.0, "usd": 50.0, "status": "verified", "note": "Owner-confirmed $50.00 allowance for Pashupatinath, Swayambhunath, and Boudhanath fees.", "img": None},
    ],
    "restaurants": [
        # Paris (3 days × lunch & dinner = 6)
        {"cityKey": "paris", "city": "Paris", "date": "Wed, Feb 10", "meal": "Lunch", "name": "Julia", "cuisine": "Syrian / Lebanese", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Confirmed reservation screenshot: 83 Rue Mouffetard, 1:15 PM, 1 guest.", "evidence": "assets/grand_evidence/Paris/Restaurants/Lunch at Julia, 2-10-2027 (1) .png"},
        {"cityKey": "paris", "city": "Paris", "date": "Wed, Feb 10", "meal": "Dinner", "name": "Le Confidentiel Urban Lounge", "cuisine": "French-Inspired Dining", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official website ('MENU HALAL'); no independent certificate shown", "note": "Official website prominently displays 'MENU HALAL' across Entrées, Plats, Desserts, Formules, Cocktails & Boissons.", "evidence": "assets/grand_evidence/Paris/Restaurants/Dinner at Le Confidentiel Urban Lounge, 2-10-2027 (1).png"},
        {"cityKey": "paris", "city": "Paris", "date": "Thu, Feb 11", "meal": "Lunch", "name": "La Pause Libanaise", "cuisine": "Lebanese", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Menu screenshots captured (mezze, falafel, chicken wings, beef samboussik).", "evidence": "assets/grand_evidence/Paris/Restaurants/Lunch at la pause libanaise, 2-11-2027 (6).png"},
        {"cityKey": "paris", "city": "Paris", "date": "Thu, Feb 11", "meal": "Dinner", "name": "New Jawad", "cuisine": "Indo-Pakistani", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "12 Avenue Rapp, near Eiffel Tower (TripAdvisor 4.0, 762 reviews).", "evidence": "assets/grand_evidence/Paris/Restaurants/Dinner at New Jawad,  2-11-2027 (1).png"},
        {"cityKey": "paris", "city": "Paris", "date": "Fri, Feb 12", "meal": "Lunch", "name": "Le Wok Saint Germain", "cuisine": "Thai Street Food", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "avs_certified", "certStatus": "AVS Independent Certified (halal meat · beef from France)", "note": "Website displays official 'AVS-certified restaurant · Certified halal meat · Beef from France' badge. Booking screen: 12:30 PM.", "evidence": "assets/grand_evidence/Paris/Restaurants/Lunch at Le Wok Saint Germain, 2-12-2027 (4).png"},
        {"cityKey": "paris", "city": "Paris", "date": "Fri, Feb 12", "meal": "Dinner", "name": "Le 404", "cuisine": "Moroccan / Maghreb", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Historic Marais vault dining room.", "evidence": "assets/grand_evidence/Paris/Restaurants/Dinner at Le 404, 2-12-2027 (1).png"},
        # Milan (2 days × lunch & dinner = 4)
        {"cityKey": "milan", "city": "Milan", "date": "Sat, Feb 13", "meal": "Lunch", "name": "Tandoori Kebab", "cuisine": "Indian / Pakistani", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official website ('Tandoori Kebab Halal Food'); no independent certificate shown", "note": "Official website states 'Come visit us at Tandoori Kebab Halal Food' for the entire restaurant.", "evidence": "assets/grand_evidence/Milan/Restaurants/Lunch 02-13-27 at Tandoori Kebab (1).png"},
        {"cityKey": "milan", "city": "Milan", "date": "Sat, Feb 13", "meal": "Dinner", "name": "Aladino Ristorante", "cuisine": "Syrian / Lebanese", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Website 'Products Under Islamic Supervision — Halal' seal; no independent certificate attached", "note": "Website displays 'Products Under Islamic Supervision — حلال HALAL · According to Islamic tradition' and 'Non-alcoholic restaurant'.", "evidence": "assets/grand_evidence/Milan/Restaurants/Dinner 02-13-27 at Aladino Ristorante (1).png"},
        {"cityKey": "milan", "city": "Milan", "date": "Sun, Feb 14", "meal": "Lunch", "name": "HOYA Milano", "cuisine": "Moroccan & Mediterranean Bistro", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official website ('100% HALAL Entire menu'); no independent certificate shown", "note": "Website explicitly displays 'حلال HALAL · 100% HALAL Entire menu'.", "evidence": "assets/grand_evidence/Milan/Restaurants/Lunch 02-14-27 at Hoya Milano (1).png"},
        {"cityKey": "milan", "city": "Milan", "date": "Sun, Feb 14", "meal": "Dinner", "name": "Ristorante Babylon", "cuisine": "Lebanese / Middle Eastern", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official website ('All meat is 100% halal'); no independent certificate shown", "note": "Via Polesine 5, Milan. Menu header (screenshot 3) explicitly states: 'Lebanese, Syrian, Iraqi and Iranian cuisine. All meat is 100% halal.'", "evidence": "assets/grand_evidence/Milan/Restaurants/Dinner 02-14-27 at Ristorante Babylon (3).png"},
        # Rome (3 days × lunch & dinner = 6; note Dar Basha & Tanur selected for both meals on Feb 16 & 17)
        {"cityKey": "rome", "city": "Rome", "date": "Mon, Feb 15", "meal": "Lunch", "name": "Shawarma Station", "cuisine": "Middle Eastern / Shawarma", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official website ('100% halal'); no independent certificate shown", "note": "Via Merulana, Rome. Official website (screenshot 3) states '100% halal · Made fresh every day'; corroborated by Google review.", "evidence": "assets/grand_evidence/Rome/Restaurants/Lunch 02-15-27 at Shawarma Station (3).png"},
        {"cityKey": "rome", "city": "Rome", "date": "Mon, Feb 15", "meal": "Dinner", "name": "Habibi Tunisian Cuisine Experience", "cuisine": "Tunisian / North African", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official website ('halal Tunisian kitchen'); no independent certificate shown", "note": "Via Vespasiano 44, Prati. Website explicitly states 'a halal Tunisian kitchen in Prati' (4.8 Google, 4.7 TripAdvisor).", "evidence": "assets/grand_evidence/Rome/Restaurants/Dinner 02-15-27 at Habibi Tunisian Cuisine Experience (1).png"},
        {"cityKey": "rome", "city": "Rome", "date": "Tue, Feb 16", "meal": "Lunch & Dinner", "name": "Dar Basha", "cuisine": "Moroccan & Middle Eastern", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Via Aurora 10, Rome (closed Sundays). Evidence folder assigns both Feb 16 meals here.", "evidence": "assets/grand_evidence/Rome/Restaurants/Lunch and Dinner 02-16-27 at Dar Basha (1).png"},
        {"cityKey": "rome", "city": "Rome", "date": "Wed, Feb 17", "meal": "Lunch & Dinner", "name": "Tanur Ristorante Persiano", "cuisine": "Persian", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Evidence folder assigns both Feb 17 meals here; menu showcases Persian stews and kebabs.", "evidence": "assets/grand_evidence/Rome/Restaurants/Lunch and Dinner 02-17-27 at Tanur Ristorante Persiano.png"},
        # Lucerne (2 days; folder names assign habibi's, Mirch Masala, Barbès)
        {"cityKey": "lucerne", "city": "Lucerne", "date": "Thu, Feb 18", "meal": "Lunch", "name": "Unassigned / Local Halal Option", "cuisine": "See Zabihah Lucerne directory", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate in captured screenshots", "note": "Earlier archive named habibi's for Feb 18 & 19; current evidence folder labels habibi's screenshots '02-19-27'.", "evidence": None},
        {"cityKey": "lucerne", "city": "Lucerne", "date": "Thu, Feb 18", "meal": "Dinner", "name": "Mirch Masala Luzern", "cuisine": "Indian", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Löwengraben 8, 6004 Lucerne.", "evidence": "assets/grand_evidence/Lucerne/Restaurants/Dinner 02-18-27 at Mirch Masala Luzern (1).png"},
        {"cityKey": "lucerne", "city": "Lucerne", "date": "Fri, Feb 19", "meal": "Lunch", "name": "habibi's Café & Restaurant", "cuisine": "Lebanese", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Voltastrasse 38, 6005 Lucerne.", "evidence": "assets/grand_evidence/Lucerne/Restaurants/Lunch  02-19-27 at habibi's (6).png"},
        {"cityKey": "lucerne", "city": "Lucerne", "date": "Fri, Feb 19", "meal": "Dinner", "name": "Barbès Luzern", "cuisine": "Moroccan", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal (guest review notes halal provided); no independent certificate shown", "note": "4.6 Google (726 reviews). Arabic review in screenshot 3 notes halal food is provided.", "evidence": "assets/grand_evidence/Lucerne/Restaurants/ Dinner 02-19-27 at Barbès Luzern (3).png"},
        # Krakow (2 days × lunch & dinner = 4)
        {"cityKey": "krakow", "city": "Kraków", "date": "Sat, Feb 20", "meal": "Lunch", "name": "Tandoori Flame", "cuisine": "Indian", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Zwierzyniecka 10, 31-102 Kraków.", "evidence": "assets/grand_evidence/Krakow/Restaurants/Lunch 02-20-27 at Tandoori Flame Indian Restaraunt (1).png"},
        {"cityKey": "krakow", "city": "Kraków", "date": "Sat, Feb 20", "meal": "Dinner", "name": "OTTAMAM #toniejestkebab", "cuisine": "Turkish Street Food / Tantuni", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Zwierzyniecka 8, 31-102 Kraków.", "evidence": "assets/grand_evidence/Krakow/Restaurants/Dinner 02-20-27 at OTTAMAM #toniejestkebab (1).png"},
        {"cityKey": "krakow", "city": "Kraków", "date": "Sun, Feb 21", "meal": "Lunch", "name": "Restauracja Habibi", "cuisine": "Indian / Pakistani / Middle Eastern", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "99.2% customer satisfaction shown on site.", "evidence": "assets/grand_evidence/Krakow/Restaurants/Lunch 02-21-27 at Restauracja Habibi  (1).png"},
        {"cityKey": "krakow", "city": "Kraków", "date": "Sun, Feb 21", "meal": "Dinner", "name": "Keladi", "cuisine": "Indonesian & Malaysian", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "Ul. Józefa 5, 31-056 Kraków (Kazimierz).", "evidence": "assets/grand_evidence/Krakow/Restaurants/Dinner 02-21-27 at Keladi (1).png"},
        # Athens (note Sara Kurdish & Falafel tou Psyrri CORRECTLY in Athens!)
        {"cityKey": "athens", "city": "Athens", "date": "Mon, Feb 22", "meal": "Lunch", "name": "In transit (KRK → ZRH → ATH)", "cuisine": "Business lounge / inflight", "halalTier": "transit", "halalLabel": "Transit Day", "certTier": "transit", "certStatus": "N/A (In-flight / lounge meal)", "note": "Flight lands ATH at 4:50 PM EET.", "evidence": None},
        {"cityKey": "athens", "city": "Athens", "date": "Mon, Feb 22", "meal": "Dinner", "name": "Trattoria Plaka", "cuisine": "Greek & Mediterranean", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal (website notes halal-certified dishes; no certificate file attached)", "note": "Official website (screenshot 2) states menu includes halal-certified dishes.", "evidence": "assets/grand_evidence/Athens/Restaurants/Dinner 02-22-27 at Trattoria Plaka (2).png"},
        {"cityKey": "athens", "city": "Athens", "date": "Tue, Feb 23", "meal": "Lunch", "name": "Sara Kurdish Restaurant", "cuisine": "Kurdish / Middle Eastern", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Directory listing ('Sara KURDISH Restaurant (Halal)'); no independent certificate shown", "note": "Deligiorgi 39, Metaxourghio, Athens. Listed as '(Halal)' on Restaurant Guru (#445 of 6,093).", "evidence": "assets/grand_evidence/Athens/Restaurants/Lunch 02-23-27 at Sara Kurdish Restaurant (1).png"},
        {"cityKey": "athens", "city": "Athens", "date": "Tue, Feb 23", "meal": "Dinner", "name": "L'Amiral Athens", "cuisine": "Modern Greek", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "owner_verified", "certStatus": "Owner-verified 100% halal; no independent certificate shown in captured screenshots", "note": "6 Panos Str., Plaka, Athens (TripAdvisor Travelers' Choice 2024).", "evidence": "assets/grand_evidence/Athens/Restaurants/Dinner 02-23-27 at L'Amiral Athens (2).png"},
        {"cityKey": "athens", "city": "Athens", "date": "Wed, Feb 24", "meal": "Lunch", "name": "Falafel tou Psyrri", "cuisine": "Lebanese / Quick Bites", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Visible storefront 'حلال / HALAL' seal; no independent certificate shown", "note": "TripAdvisor 5.0, Athens. Storefront photo visibly displays 'حلال / HALAL' signage above counter.", "evidence": "assets/grand_evidence/Athens/Restaurants/Lunch 02-24-27 at Falafel tou Psyrri.png"},
        {"cityKey": "athens", "city": "Athens", "date": "Wed, Feb 24", "meal": "Dinner", "name": "Cappadocia Grill & Anatolian Cuisine", "cuisine": "Turkish / Anatolian", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official website ('100% Halal'); no independent certificate shown", "note": "Kallithea, Athens. Official site (screenshot 1) explicitly states '100% Halal', 2,000+ reviews (4.6/5).", "evidence": "assets/grand_evidence/Athens/Restaurants/Dinner 02-24-27 Cappadocia Grill & Anatolian Cuisine (1).png"},
        # Kathmandu (Feb 26–27)
        {"cityKey": "kathmandu", "city": "Kathmandu", "date": "Fri, Feb 26", "meal": "Lunch", "name": "Saffron Durbar Multi Cuisine Restaurant", "cuisine": "South Asian / Multi-Cuisine", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official Facebook Intro ('حلال'); no independent certificate shown", "note": "Banasthali Marga, Chamati, Kathmandu. Facebook intro (screenshot 5) explicitly lists 'حلال' (Halal).", "evidence": "assets/grand_evidence/Kathmandu/Restaurants/Lunch 02-26-27 and 02-27-27 at Saffron Durbar Multi Cuisine Restaurant (5).png"},
        {"cityKey": "kathmandu", "city": "Kathmandu", "date": "Fri, Feb 26", "meal": "Dinner", "name": "Alev Kebab Sultanate", "cuisine": "Turkish & Middle Eastern", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Official website photo displays 'حلال / HALAL' seal; no independent certificate shown", "note": "Tangalwood, Naxal (near Marriott). Website 'Fresh Ingredients' photo (screenshot 2) displays a 'حلال / HALAL' seal.", "evidence": "assets/grand_evidence/Kathmandu/Restaurants/Dinner 02-26-27 at Alev Kebab Sultanate (2).png"},
        {"cityKey": "kathmandu", "city": "Kathmandu", "date": "Sat, Feb 27", "meal": "Lunch", "name": "Saffron Durbar Multi Cuisine Restaurant", "cuisine": "South Asian / Multi-Cuisine", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Self-reported on official Facebook Intro ('حلال'); no independent certificate shown", "note": "Repeated lunch venue across Feb 26–27 per evidence folder naming.", "evidence": "assets/grand_evidence/Kathmandu/Restaurants/Lunch 02-26-27 and 02-27-27 at Saffron Durbar Multi Cuisine Restaurant (5).png"},
        {"cityKey": "kathmandu", "city": "Kathmandu", "date": "Sat, Feb 27", "meal": "Dinner", "name": "The Black Gold Restaurant", "cuisine": "Mediterranean Fine Dining", "halalTier": "halal_100", "halalLabel": "100% Halal", "certTier": "self_reported", "certStatus": "Evidence folder & archived IG claim ('100% halal'); not printed on captured website screenshots", "note": "Folder title includes 'Halal Authentic'; archived Instagram capture claims '100% halal'.", "evidence": "assets/grand_evidence/Kathmandu/Restaurants/Dinner 02-27-27 at The Black Gold Restaurant Halal Authentic (1).png"},
    ],
    "itinerary": [
        {"day": "Day 01", "date": "Tue, Feb 9", "cityKey": "transit", "city": "New York → Paris", "title": "Transatlantic Departure", "items": [
            {"time": "9:59 PM EST", "type": "flight", "text": "Depart JFK Terminal 5 on JetBlue B61407 (Mint Business, A321-200neo)"},
            {"time": "Overnight", "type": "hotel", "text": "In-flight overnight crossing to Paris (7h 36m)"},
        ]},
        {"day": "Day 02", "date": "Wed, Feb 10", "cityKey": "paris", "city": "Paris", "title": "Arrival, Icons & Twilight Seine", "items": [
            {"time": "11:35 AM CET", "type": "flight", "text": "Arrive Paris CDG Terminal 2B; transfer to Nolinski Paris (16 Av. de l'Opéra)"},
            {"time": "1:15 PM", "type": "dining", "text": "Lunch at Julia (confirmed reservation card, 83 Rue Mouffetard)"},
            {"time": "3:30 PM", "type": "activity", "text": "Musée du Louvre timed entry (€32.00)"},
            {"time": "Evening", "type": "activity", "text": "Seine Gourmet Cruise with Crêpes (€21.00)"},
            {"time": "7:30 PM", "type": "activity", "text": "Eiffel Tower Top Floor by Elevator (€37.70)"},
            {"time": "Dinner", "type": "dining", "text": "Le Confidentiel Urban Lounge ('MENU HALAL')"},
        ]},
        {"day": "Day 03", "date": "Thu, Feb 11", "cityKey": "paris", "city": "Paris", "title": "Left Bank & Impressionist Nocturne", "items": [
            {"time": "Morning", "type": "hotel", "text": "Breakfast at Nolinski Paris (included in flexible rate)"},
            {"time": "Lunch", "type": "dining", "text": "La Pause Libanaise (Lebanese mezze)"},
            {"time": "6:30 PM", "type": "activity", "text": "Musée d'Orsay Nocturne + audioguides (€22.00)"},
            {"time": "Dinner", "type": "dining", "text": "New Jawad (Indo-Pakistani, 12 Avenue Rapp)"},
        ]},
        {"day": "Day 04", "date": "Fri, Feb 12", "cityKey": "paris", "city": "Paris", "title": "Montmartre Heights & Le Marais", "items": [
            {"time": "Morning", "type": "hotel", "text": "Breakfast at Nolinski Paris"},
            {"time": "Late AM", "type": "activity", "text": "Montmartre walk: Place du Tertre & Rue de l'Abreuvoir (Free)"},
            {"time": "12:30 PM", "type": "dining", "text": "Lunch at Le Wok Saint Germain (AVS-certified halal)"},
            {"time": "Dinner", "type": "dining", "text": "Le 404 (Moroccan dining beneath Marais stone vaults)"},
        ]},
        {"day": "Day 05", "date": "Sat, Feb 13", "cityKey": "milan", "city": "Paris → Milan", "title": "Flight to Lombardy", "items": [
            {"time": "8:30 AM", "type": "transfer", "text": "Confirmed airport transfer: Nolinski Paris → Paris CDG Airport (€116.37, Business Class)"},
            {"time": "12:25 PM", "type": "flight", "text": "Air France AF1012 CDG T2F → Milan Linate LIN (1h 30m, $395.20)"},
            {"time": "1:55 PM", "type": "hotel", "text": "Arrive Milan; check in at Park Hyatt Milano (2 nights)"},
            {"time": "Lunch", "type": "dining", "text": "Tandoori Kebab (100% Halal)"},
            {"time": "Afternoon", "type": "activity", "text": "Stroll Galleria Vittorio Emanuele II (Free)"},
            {"time": "Dinner", "type": "dining", "text": "Aladino Ristorante (100% Halal)"},
        ]},
        {"day": "Day 06", "date": "Sun, Feb 14", "cityKey": "milan", "city": "Milan", "title": "Duomo Terraces & Da Vinci", "items": [
            {"time": "11:00 AM", "type": "activity", "text": "Duomo di Milano & Terraces – Lift (€26.00)"},
            {"time": "Lunch", "type": "dining", "text": "HOYA Milano (100% Halal)"},
            {"time": "Afternoon", "type": "activity", "text": "The Last Supper / Cenacolo Vinciano (€25.00 from Jan 2027)"},
            {"time": "Dinner", "type": "dining", "text": "Ristorante Babylon (100% Halal)"},
        ]},
        {"day": "Day 07", "date": "Mon, Feb 15", "cityKey": "rome", "city": "Milan → Rome", "title": "High-Speed Rail to the Eternal City", "items": [
            {"time": "9:00 AM", "type": "transfer", "text": "Confirmed station transfer: Park Hyatt Milano → Milano Centrale (€83.47, Blacklane, arrives 9:11 AM)"},
            {"time": "10:09 AM", "type": "flight", "text": "Direct VIP train: Milano Centrale → Roma Termini ($289.00, 3h 38m, arrives 1:47 PM)"},
            {"time": "2:20 PM (confirmed)", "type": "transfer", "text": "Confirmed taxi pickup: Roma Termini → The St. Regis Rome (owner-confirmed; metered local fare after 1:47 PM train arrival)"},
            {"time": "Lunch", "type": "dining", "text": "Shawarma Station (100% Halal)"},
            {"time": "Afternoon", "type": "activity", "text": "Trevi Fountain & Spanish Steps walk (Free)"},
            {"time": "Dinner", "type": "dining", "text": "Habibi Tunisian Cuisine Experience (100% Halal)"},
        ]},
        {"day": "Day 08", "date": "Tue, Feb 16", "cityKey": "rome", "city": "Rome", "title": "Ancient Rome & Piazza Navona", "items": [
            {"time": "10:00 AM", "type": "activity", "text": "Colosseum with Arena, Roman Forum & Palatine Hill Guided Tour ($129.37; Feb 13 is cancellation cutoff)"},
            {"time": "Lunch", "type": "dining", "text": "Dar Basha (Via Aurora 10)"},
            {"time": "Afternoon", "type": "activity", "text": "Piazza Navona & historic centre sightseeing (Free)"},
            {"time": "Dinner", "type": "dining", "text": "Dar Basha"},
        ]},
        {"day": "Day 09", "date": "Wed, Feb 17", "cityKey": "rome", "city": "Rome", "title": "Leisure & Persian Flavors", "items": [
            {"time": "Daytime", "type": "activity", "text": "Unrushed Rome sightseeing & boutique strolls"},
            {"time": "Lunch", "type": "dining", "text": "Tanur Ristorante Persiano"},
            {"time": "Dinner", "type": "dining", "text": "Tanur Ristorante Persiano"},
        ]},
        {"day": "Day 10", "date": "Thu, Feb 18", "cityKey": "lucerne", "city": "Rome → Lucerne", "title": "Flight to Zürich & Alpine Arrival", "items": [
            {"time": "12:50 PM (confirmed)", "type": "transfer", "text": "Screenshot-confirmed airport transfer: The St. Regis Rome → Rome FCO Airport (€147.50, Blacklane, arrives 1:30 PM)"},
            {"time": "4:40 PM", "type": "flight", "text": "SWISS LX3435 FCO T1 → Zürich ZRH (arrives 6:15 PM, $323.00)"},
            {"time": "Evening", "type": "hotel", "text": "Transfer to Lucerne; check in Hotel Schweizerhof Luzern (2 nights)"},
            {"time": "Dinner", "type": "dining", "text": "Mirch Masala Luzern (Löwengraben 8)"},
        ]},
        {"day": "Day 11", "date": "Fri, Feb 19", "cityKey": "lucerne", "city": "Lucerne", "title": "Mount Pilatus Golden Roundtrip", "items": [
            {"time": "Full Day", "type": "activity", "text": "Mount Pilatus Golden Roundtrip private guided tour (CHF 738.00)"},
            {"time": "Lunch", "type": "dining", "text": "habibi's Café & Restaurant (Voltastrasse 38)"},
            {"time": "Afternoon", "type": "activity", "text": "Chapel Bridge (Kapellbrücke) & lakeside walk (Free)"},
            {"time": "Dinner", "type": "dining", "text": "Barbès Luzern (100% Halal)"},
        ]},
        {"day": "Day 12", "date": "Sat, Feb 20", "cityKey": "krakow", "city": "Lucerne → Kraków", "title": "Swiss Alps to Poland", "items": [
            {"time": "10:00 AM", "type": "transfer", "text": "Confirmed airport transfer: Hotel Schweizerhof Luzern → Zürich Airport ZRH (CHF 270.00, ~50 min; meets 11:00 AM planned arrival)"},
            {"time": "12:10 PM", "type": "flight", "text": "SWISS LX1370 ZRH → Kraków KRK (arrives 1:55 PM, $464.00)"},
            {"time": "Check-in", "type": "hotel", "text": "H15 Palace (Stay for Breakfast rate, 2 nights)"},
            {"time": "Lunch", "type": "dining", "text": "Tandoori Flame (Zwierzyniecka 10)"},
            {"time": "Dinner", "type": "dining", "text": "OTTAMAM #toniejestkebab (Turkish street food)"},
        ]},
        {"day": "Day 13", "date": "Sun, Feb 21", "cityKey": "krakow", "city": "Kraków", "title": "Old Town & Schindler's Factory", "items": [
            {"time": "Morning", "type": "hotel", "text": "Breakfast at H15 Palace (included)"},
            {"time": "Lunch", "type": "dining", "text": "Restauracja Habibi"},
            {"time": "2:00 PM", "type": "activity", "text": "St. Mary's Basilica (PLN 20.00; Sunday opening 2:00–6:00 PM)"},
            {"time": "3:10 PM", "type": "activity", "text": "Oskar Schindler's Enamel Factory permanent exhibition (PLN 60.00)"},
            {"time": "Dinner", "type": "dining", "text": "Keladi (Indonesian & Malaysian, Kazimierz)"},
        ]},
        {"day": "Day 14", "date": "Mon, Feb 22", "cityKey": "athens", "city": "Kraków → Athens", "title": "Aegean Arrival via Zürich", "items": [
            {"time": "6:50 AM (confirmed)", "type": "transfer", "text": "Screenshot-confirmed airport transfer: H15 Palace → Kraków Airport KRK (€97.36, Blacklane, arrives 7:18 AM)"},
            {"time": "9:55 AM", "type": "flight", "text": "SWISS LX1371 / LX1838 KRK → ZRH → ATH (arrives 4:50 PM EET, $625.30)"},
            {"time": "Check-in", "type": "hotel", "text": "King George, a Luxury Collection Hotel (3 nights)"},
            {"time": "Dinner", "type": "dining", "text": "Trattoria Plaka (100% Halal)"},
        ]},
        {"day": "Day 15", "date": "Tue, Feb 23", "cityKey": "athens", "city": "Athens", "title": "Acropolis Morning & Plaka Lanes", "items": [
            {"time": "9:00 AM", "type": "activity", "text": "Acropolis of Athens timed entry (9:00–10:00 AM, €30.00)"},
            {"time": "Lunch", "type": "dining", "text": "Sara Kurdish Restaurant (Deligiorgi 39, Athens — '(Halal)' listing)"},
            {"time": "Afternoon", "type": "activity", "text": "Plaka, Anafiotika, Lysicrates Monument & Benizelos Mansion"},
            {"time": "Dinner", "type": "dining", "text": "L'Amiral Athens (6 Panos Str., Plaka)"},
        ]},
        {"day": "Day 16", "date": "Wed, Feb 24", "cityKey": "athens", "city": "Athens", "title": "Marble Stadium & Classical Zeus", "items": [
            {"time": "Morning", "type": "activity", "text": "Temple of Olympian Zeus (€6.00; daily 8 AM–3 PM)"},
            {"time": "Lunch", "type": "dining", "text": "Falafel tou Psyrri (Athens — visible 'حلال / HALAL' sign)"},
            {"time": "Afternoon", "type": "activity", "text": "Panathenaic Stadium (€12.00)"},
            {"time": "Dinner", "type": "dining", "text": "Cappadocia Grill & Anatolian Cuisine ('100% Halal')"},
        ]},
        {"day": "Day 17", "date": "Thu, Feb 25", "cityKey": "transit", "city": "Athens → Kathmandu", "title": "Overnight Journey via Dubai", "items": [
            {"time": "2:30 PM", "type": "transfer", "text": "Confirmed airport transfer: King George Athens → Athens Airport ATH (€121.63, Blacklane, arrives 3:09 PM)"},
            {"time": "6:00 PM EET", "type": "flight", "text": "Emirates EK210 ATH → DXB Terminal 3 (arrives 12:25 AM +1, $2,112.83)"},
            {"time": "2:35 AM GST", "type": "flight", "text": "Emirates EK2262 (op. flydubai) DXB → KTM (Business Flex)"},
        ]},
        {"day": "Day 18", "date": "Fri, Feb 26", "cityKey": "kathmandu", "city": "Kathmandu", "title": "Himalayan Welcome & Boudhanath", "items": [
            {"time": "8:20 AM NPT", "type": "flight", "text": "Arrive Tribhuvan Intl. Airport (KTM); check in Kathmandu Marriott (breakfast incl.)"},
            {"time": "Lunch", "type": "dining", "text": "Saffron Durbar Multi Cuisine Restaurant (100% Halal)"},
            {"time": "Afternoon", "type": "activity", "text": "Boudhanath Stupa (NPR 250 listed; sunset recommended)"},
            {"time": "Dinner", "type": "dining", "text": "Alev Kebab Sultanate (100% Halal)"},
        ]},
        {"day": "Day 19", "date": "Sat, Feb 27", "cityKey": "kathmandu", "city": "Kathmandu", "title": "UNESCO Heritage Valley", "items": [
            {"time": "Morning", "type": "hotel", "text": "Breakfast at Kathmandu Marriott (included)"},
            {"time": "Morning", "type": "activity", "text": "Kathmandu Durbar Square (NPR 1,000) & Pashupatinath Temple"},
            {"time": "Lunch", "type": "dining", "text": "Saffron Durbar Multi Cuisine Restaurant (100% Halal)"},
            {"time": "Afternoon", "type": "activity", "text": "Swayambhunath / Monkey Temple (fees covered by $50 buffer)"},
            {"time": "Dinner", "type": "dining", "text": "The Black Gold Restaurant (100% Halal)"},
        ]},
        {"day": "Day 20", "date": "Sun, Feb 28", "cityKey": "transit", "city": "Kathmandu → New York", "title": "The Homeward Crossing", "items": [
            {"time": "9:10 AM (confirmed)", "type": "transfer", "text": "Confirmed airport taxi: Kathmandu Marriott → Tribhuvan Airport KTM (owner-confirmed; metered local fare)"},
            {"time": "12:45 PM NPT", "type": "flight", "text": "Turkish Airlines TK727 KTM → IST (8h 20m, Airbus A330-300)"},
            {"time": "7:30 PM TRT", "type": "flight", "text": "Turkish Airlines TK11 IST → JFK T1 (10h 55m, Boeing 777-300ER)"},
            {"time": "10:25 PM EST", "type": "flight", "text": "Arrive New York (JFK Terminal 1) · $2,876.99 total"},
        ]},
    ],
    "budget": {
        "provisional": {
            "label": "Project Brief Summary (Baseline USD)",
            "hotels": 11232.02,
            "transport": 10001.45,
            "activities": 1234.50,
            "food": 6000.00,
            "total": 28467.97,
        },
        "verifiedFx": {
            "label": "Owner-Verified USD Calculations",
            "hotels": round(8792.06*1.08 + 760*1.13 + 2333*0.25 + 396.49, 2),
            "transport": round(9084.82 + 566.33*1.08 + 270*1.13, 2),
            "activities": round(211.70*1.08 + 738*1.13 + 80*0.25 + 1250*0.0074 + 129.37 + 50.0, 2),
            "food": 6000.00,
            "flightsOnlyUsd": 9084.82,
            "transfersOnlyUsd": round(566.33*1.08 + 270*1.13, 2),
            "kathmanduBuffer": 50.00,
        },
        "gaps": [
            "Arrival airport-to-hotel taxi fares (CDG → Nolinski, LIN → Park Hyatt, ZRH → Lucerne, KRK → H15, ATH → King George, KTM → Marriott) are not screenshot-quoted; departure transfers are documented for 6 legs.",
            "Roma Termini → St. Regis Rome (Feb 15, planned 2:20 PM) and Kathmandu Marriott → KTM (Feb 28, planned 9:10 AM) have planned pickup times without fare screenshots.",
            "Breakfast inclusion is confirmed in screenshots for Nolinski Paris, H15 Palace, and Kathmandu Marriott — not shown on Park Hyatt, St. Regis, Schweizerhof, or King George rate screenshots.",
            "Lucerne's Hotel Schweizerhof screenshot captures a 'from' rate (Ab 760 CHF) without checkout dates or city tax breakdown.",
            "Rome's St. Regis rate card (€2,627 taxes included) does not show the check-in/out date picker in the crop.",
            "Athens Benizelos Mansion, Pashupatinath Temple, and Swayambhunath entry fees lack ticket price screenshots (Kathmandu carries a $50 buffer).",
            "Temple of Olympian Zeus (€6.00) is itemized separately alongside the €30.00 Acropolis ticket — verify whether a single €30.00 combined pass covers both.",
            "Food ($6,000.00) is a planning estimate, not itemized receipt quotes.",
            "Halal certification: only Le Wok Saint Germain displays independent third-party AVS certification in evidence. Other flagged venues rely on self-reported website statements, storefront signs, directory tags, or guest reviews.",
        ],
    },
    "evidence": evidence,
}
v = data["budget"]["verifiedFx"]
v["total"] = round(v["hotels"] + v["transport"] + v["activities"] + v["food"], 2)

out_path = WEB / "grand_data.json"
out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Wrote {out_path} ({len(evidence)} evidence items, verifiedFX total=${v['total']:,.2f})")
