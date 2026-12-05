"""40 stories for Saturday 5 December 2026 — all verified 5 Dec (see
final-stories-5des.md in the goal workspace for the audit trail, including
the one replacement and two upgrades made during the build).

MAIN tuples: (n, region, field, label, headline, summary, chip, source, art)
ADD tuples:   (n, region, field, title, source, label, chip)
"""
MAIN = [
(1, "N. AMERICA", "Law", "CONFIRMED",
 "FIRST U.S. MILITARY EXECUTION SINCE 1961 SET FOR SATURDAY",
 "Nidal Hasan, 56, convicted of the 2009 Fort Hood shooting that killed "
 "13, is set to face a firing squad at 1pm CST after the Supreme Court "
 "refused to stop it.",
 "65 YEARS · SINCE 1961", "Reuters", "hasan"),
(2, "MIDDLE EAST", "Sports", "OFFICIAL",
 "ADESANYA VS KOPYLOV HEADLINE UFC RIYADH",
 "Middleweight main event at The Venue, Riyadh: Adesanya faces Kopylov, "
 "drafted in three days ago after Shara Magomedov fell ill. Garry vs "
 "Amosov co-headlines.",
 "3 DAYS · KOPYLOV'S NOTICE", "UFC", "ufc"),
(3, "N. AMERICA", "Sports", "CONFIRMED",
 "CHAMPIONSHIP SATURDAY: SIX TITLES, THEN THE ERA ENDS",
 "ACC, MAC, SWAC, SEC, Big Ten and American titles are decided today — "
 "the last time, as the playoff expands to 24 teams in 2027 and title "
 "games are scrapped.",
 "6 TITLES DECIDED TODAY", "NBC Sports", "cfb"),
(4, "MIDDLE EAST", "Sports", "OFFICIAL",
 "F1 SEASON FINALE: QUALIFYING IN ABU DHABI",
 "The last pole of 2026 is fought for at Yas Marina, round 23 of 23. "
 "Norris was fastest in Friday practice, ahead of Verstappen and "
 "Russell.",
 "ROUND 23 OF 23", "Formula 1", "f1"),
(5, "N. AMERICA", "Space", "CONFIRMED",
 "FALCON 9 TO LAUNCH SPY SATELLITE NROL-132",
 "SpaceX launches the NRO's 16th batch of reconnaissance satellites "
 "from Vandenberg at 19:48 UTC, after a one-day delay. It is "
 "California's 81st launch of 2026.",
 "16TH NRO BATCH · 19:48 UTC", "SpaceX", "spacex"),
(6, "OCEANIA", "Sports", "CONFIRMED",
 "WBBL FINAL: SIXERS MEET SCORCHERS IN SYDNEY",
 "The 12th WBBL final at North Sydney Oval: regular-season winners "
 "Sydney Sixers (9-1) face Perth Scorchers, who won through on a "
 "Super Over.",
 "SIXERS 9-1 IN SEASON", "cricket.com.au", "wbbl"),
(7, "SE ASIA", "Sports", "OFFICIAL",
 "RALLYCROSS WORLD CUP DEBUTS IN JAKARTA",
 "Indonesia hosts the FIA Rallycross World Cup for the first time at "
 "Ancol: 28 drivers from 12 nations, Loeb vs Kristoffersson, and "
 "15-year-old local Kingston Effendi.",
 "28 DRIVERS · 12 NATIONS", "FIA", "rallycross"),
(8, "EUROPE", "Sports", "OFFICIAL",
 "CHELSEA VS LIVERPOOL TOP PREMIER LEAGUE SATURDAY",
 "Matchday 14: Alonso returns to Stamford Bridge as Chelsea host "
 "Liverpool at 12:30 GMT, with six more games including Man Utd vs "
 "Coventry and Brentford vs Man City.",
 "7 GAMES TODAY", "TNT Sports", "epl"),
(9, "N. AMERICA", "Sports", "CONFIRMED",
 "NBA CUP QUARTERS: LEBRON IN ATLANTA, WEMBY VS FLAGG",
 "Two quarter-finals tip off tonight UTC: 76ers at Hawks (00:00 UTC) "
 "and Spurs at Mavericks (02:30 UTC) — Wembanyama against No. 1 pick "
 "Cooper Flagg.",
 "2 QUARTER-FINALS", "Yahoo Sports", "nba"),
(10, "OCEANIA", "Transport", "REPORTED",
 "VIRGIN AUSTRALIA CABIN CREW BEGIN WORK BANS",
 "Flight attendants start work bans today — no cabin cleaning or "
 "onboard sales — ahead of Monday stoppages, as the union's 1,300 "
 "members press their pay claim.",
 "1,300 CREW · BANS START", "ABC News", "virgin"),
(11, "N. AMERICA", "Sports", "CONFIRMED",
 "NHL: FOUR GAMES OPEN SATURDAY, 12 MORE TO COME",
 "Friday-night games count as Saturday UTC: Sharks at Islanders, "
 "Blackhawks at Blues, Sabres at Canucks and Kraken at Ducks, then 12 "
 "more from 18:00 UTC.",
 "4 GAMES · FROM 00:00 UTC", "Sportradar", "nhl"),
(12, "EUROPE", "Sports", "CONFIRMED",
 "EUROPE'S BIG FOUR LEAGUES PLAY 16 GAMES",
 "Bundesliga, La Liga, Serie A and Ligue 1 fill Saturday: "
 "Leverkusen-Gladbach, Barcelona-Celta, Napoli-Lecce and Monaco-Angers "
 "among the 16 fixtures.",
 "16 GAMES · 4 LEAGUES", "Sky Sports", "euro"),
(13, "OCEANIA", "Climate", "OFFICIAL",
 "HEAT EASES ON THE COAST, INLAND STILL 44°C",
 "The Bureau of Meteorology forecasts Sydney down to 28°C from "
 "Friday's 39-40°C, but Moomba, Oodnadatta and Birdsville still face "
 "44°C under a severe heatwave watch.",
 "44°C · INLAND PEAK", "Bureau of Meteorology", "heat"),
]
ADD = [
(14, "CARIBBEAN", "Sports", "HERO WORLD CHALLENGE: SCHEFFLER LEADS AT -10",
 "Golf.com", "CONFIRMED", "SCHEFFLER -10 · TIGER +8, LAST"),
(15, "EUROPE", "Sports", "UK SNOOKER SEMIS: TRUMP VS CHANG IN YORK",
 "Sky Sports", "CONFIRMED", "£312,500 · WINNER'S PRIZE"),
(16, "N. AMERICA", "Sports", "SUPER-G AT BEAVER CREEK: ODERMATT CHASES AGAIN",
 "FIS", "CONFIRMED", "1ST SUPER-G OF SEASON"),
(17, "AFRICA", "Sports", "URC ROUND 6: SHARKS VS STORMERS DERBY",
 "SA Rugby Mag", "CONFIRMED", "6 GAMES TODAY"),
(18, "AFRICA", "Sports", "HSBC SVNS CAPE TOWN OPENS: DAY 1 OF SEVENS",
 "RugbyPass", "REPORTED", "DAY 1 · 5-6 DEC"),
(19, "ASIA", "Sports", "JUDO GRAND SLAM TOKYO: DAY 1, SEVEN TITLES",
 "IJF", "OFFICIAL", "394 JUDOKA · 67 NATIONS"),
(20, "ASIA", "Sports", "PGL MAJOR SINGAPORE: STAGE 3, DAY 4",
 "HLTV", "CONFIRMED", "6 BO3 MATCHES"),
(21, "EUROPE", "Sports", "BIATHLON PURSUITS AT HOCHFILZEN",
 "Nordic Mag", "CONFIRMED", "2 PURSUITS · 11:15 UTC"),
(22, "OCEANIA", "Sports", "NZ VS WEST INDIES: DAY 4 OF 1ST TEST",
 "Cricbuzz", "CONFIRMED", "DAY 4 · CHRISTCHURCH"),
(23, "OCEANIA", "Sports", "SHEFFIELD SHIELD: WA 228/4, TRAIL BY 177",
 "cricket.com.au", "CONFIRMED", "DAY 3 · SCG"),
(24, "OCEANIA", "Sports", "A-LEAGUE: WANDERERS HOST PERTH GLORY",
 "A-League", "CONFIRMED", "19:40 AEDT · ONE GAME"),
(25, "OCEANIA", "Sports", "NBL SATURDAY: CAIRNS VS PHOENIX, ADELAIDE VS TASMANIA",
 "NBL", "CONFIRMED", "2 GAMES"),
(26, "N. AMERICA", "Sports", "MLS EAST SEMI: REVOLUTION VS CREW",
 "Sportradar", "CONFIRMED", "19:30 ET · GILLETTE"),
(27, "MIDDLE EAST", "Sports", "F2 SPRINT RACE AT YAS MARINA",
 "Formula 1", "REPORTED", "12:15 UTC START"),
(28, "GLOBAL", "Sports", "WORLD CHESS: REST DAY, SINDAROV LEADS 5.5-3.5",
 "Chess.com", "CONFIRMED", "GAME 10 ON SUNDAY"),
(29, "GLOBAL", "Space", "ASTEROID 2026 WN4 PASSES EARTH SATURDAY",
 "NASA JPL", "CONFIRMED", "2.56M KM · 6.7 MOON DIST"),
(30, "EUROPE", "Sports", "GOLDEN SPIN OF ZAGREB: FINALS DAY",
 "Golden Skate", "CONFIRMED", "2 FINALS · 13:00 CET"),
(31, "N. AMERICA", "Politics", "TRUMP HOSTS TWO WHITE HOUSE CHRISTMAS RECEPTIONS",
 "White House", "OFFICIAL", "2 RECEPTIONS · CLOSED PRESS"),
(32, "N. AMERICA", "Defence", "REAGAN DEFENSE FORUM: DAY 2 IN SIMI VALLEY",
 "Reagan Foundation", "OFFICIAL", "DAY 2 · FULL PROGRAMME"),
(33, "OCEANIA", "Sports", "AUSTRALIAN CHAMPIONSHIP FINAL SET FOR 11 DEC",
 "Football Australia", "REPORTED", "FINAL · 11 DEC"),
(34, "OCEANIA", "Culture", "PERTH CHRISTMAS PAGEANT RETURNS TO ST GEORGES TCE",
 "City of Perth", "CONFIRMED", "19:00-21:00 · FREE"),
(35, "N. AMERICA", "Sports", "NHL SATURDAY: 12 MORE GAMES FROM 18:00 UTC",
 "Sportradar", "CONFIRMED", "12 GAMES"),
(36, "N. AMERICA", "Sports", "FCS PLAYOFFS: EIGHT 2ND-ROUND GAMES",
 "NCAA.com", "CONFIRMED", "8 GAMES · NOON-10PM ET"),
(37, "EUROPE", "Sports", "TOP 14 ROUND 11: TOULOUSE VS RACING 92",
 "Sky Sports", "CONFIRMED", "6 GAMES"),
(38, "EUROPE", "Sports", "PREMIERSHIP: GLOUCESTER VS NEWCASTLE, QUINS VS LEICESTER",
 "Sky Sports", "CONFIRMED", "3 GAMES"),
(39, "N. AMERICA", "Sports", "USL SUPER LEAGUE SEMI: DC POWER VS SPORTING JAX",
 "USL", "REPORTED", "13:00 ET · AUDI FIELD"),
(40, "OCEANIA", "Sports", "ROSEHILL GARDENS RACEDAY IN SYDNEY",
 "City Guide", "REPORTED", "SATURDAY RACEDAY"),
]
NUMBERS = [("65", "YEARS SINCE LAST US MILITARY EXECUTION"),
           ("6", "CONFERENCE TITLES DECIDED"),
           ("44°C", "INLAND AUSTRALIA PEAK"),
           ("2.56M KM", "ASTEROID 2026 WN4 FLYBY"),
           ("394", "JUDOKA AT TOKYO GRAND SLAM"),
           ("1,300", "VIRGIN AUSTRALIA CABIN CREW"),
           ("£312,500", "UK SNOOKER WINNER'S PRIZE")]
TIMELINE = [("00:00", "NBA CUP QF 1"), ("02:30", "NBA CUP QF 2"),
            ("08:20", "WBBL FINAL"), ("12:30", "CHELSEA-LIVERPOOL"),
            ("14:00", "F1 QUALIFYING"), ("18:00", "UFC MAIN CARD"),
            ("19:00", "HASAN EXECUTION DUE"), ("19:48", "SPACEX NROL-132")]
REGIONS = [("N. AMERICA", 12), ("OCEANIA", 10), ("EUROPE", 7),
           ("MIDDLE EAST", 3), ("ASIA", 2), ("AFRICA", 2),
           ("SE ASIA", 1), ("CARIBBEAN", 1), ("GLOBAL", 2)]
