"""Texts of the page "How does it work" / "So funktioniert es", English and German side by side.

Source: the pitch decks of December 2026 (five steps, app, season timeline, kit). Built into the page by
tools/how_it_works.py. Rules for the wording: design-system/README.md and design-system/Deutsch.md.
Technical and internal details from the decks are left out on purpose: this page is public."""


def T(en, de): return {'en': en, 'de': de}


HERO = {
    'eyebrow': T('How does it work', 'So funktioniert es'),
    'h1': T(('One strip, one reader, one app:', 'a measured nitrogen rate in minutes'),
            ('Ein Teststreifen, ein Messgerät, eine App:', 'in wenigen Minuten zur Stickstoffmenge')),
    'lead': T('NutriSen measures the nitrate in the plant sap, right in your field. The app turns the reading into a nitrogen rate for each zone.',
              'NutriSen misst das Nitrat im Pflanzensaft, direkt auf Ihrem Feld. Die App macht aus dem Messwert eine Stickstoffmenge für jede Zone.'),
    'pills': [T('Nitrate · validated', 'Nitrat · validiert'), T('Phosphate · validated', 'Phosphat · validiert')],
}

STEPS = {
    'eyebrow': T('On the field', 'Auf dem Feld'),
    'h2': T('From the plant to the result in five steps', 'In fünf Schritten von der Pflanze zum Ergebnis'),
    'items': [  # image, alt text, title, text
        ('step1', T('Hands cutting a wheat plant with scissors', 'Hände schneiden eine Weizenpflanze mit der Schere ab'),
         T('Take plants', 'Pflanzen entnehmen'),
         T('Cut a few plants at the measuring point the app shows you.',
           'Schneiden Sie einige Pflanzen an dem Messpunkt ab, den die App Ihnen zeigt.')),
        ('step2', T('Plant stems in the hand press', 'Pflanzenstängel in der Handpresse'),
         T('Press the sap', 'Saft pressen'),
         T('Put the stems in the hand press and squeeze out the sap.',
           'Geben Sie die Stängel in die Handpresse und pressen Sie den Saft aus.')),
        ('step3', T('Sap from the press touches the test strip', 'Saft aus der Presse berührt den Teststreifen'),
         T('Fill the test strip', 'Teststreifen befüllen'),
         T('Hold the strip to the drop of sap on the press.',
           'Halten Sie den Teststreifen an den Safttropfen an der Presse.')),
        ('step4', T('Test strip being inserted into the reader', 'Teststreifen wird in das Messgerät eingesetzt'),
         T('Insert into the reader', 'Streifen einsetzen'),
         T('Put the strip into the handheld reader and close the lid.',
           'Stecken Sie ihn in das Messgerät und schließen Sie die Tür.')),
        ('step5', T('Handheld reader showing the finished result', 'Messgerät in der Hand mit fertigem Ergebnis'),
         T('Read the result', 'Ergebnis ablesen'),
         T('After a few minutes the reader shows the nitrate value and sends it to the app.',
           'Nach wenigen Minuten zeigt das Messgerät den Nitratwert und sendet ihn an die App.')),
    ],
    'usp': [T('No dilution', 'Ohne Verdünnen'), T('No calibration', 'Ohne Kalibrieren'), T('No lab skills', 'Ohne Laborwissen')],
    'lab': (T('Checked against the lab.', 'Mit dem Labor verglichen.'),
            T('In wheat sap, our readings showed no statistically significant difference from the reference method in the lab.',
              'Im Weizensaft unterscheiden sich unsere Messwerte statistisch nicht signifikant von der Referenzmethode im Labor.')),
}

APP = {
    'eyebrow': T('In the app', 'In der App'),
    'h2': T('The app turns each reading into a nitrogen rate per zone', 'Die App macht aus jeder Messung eine Stickstoffmenge je Zone'),
    'status': T('The app is still in testing. The launch is expected in 2027.', 'Die App ist noch in der Testphase. Der Start wird für 2027 erwartet.'),
    'items': [  # image, alt text, tag, title, text
        ('fields', T('App screen: field boundaries on a satellite map', 'App-Ansicht: Feldgrenzen auf einer Satellitenkarte'),
         T('Once', 'Einmalig'), T('Your fields', 'Ihre Felder'),
         T('Draw your field boundaries once. The weather data comes from the German weather service DWD. Your data belongs to you.',
           'Sie zeichnen die Feldgrenzen einmal ein. Die Wetterdaten kommen vom Deutschen Wetterdienst (DWD). Ihre Daten gehören Ihnen.')),
        ('zones', T('App screen: a field divided into two zones with a measuring point in each', 'App-Ansicht: ein Feld mit zwei Zonen und je einem Messpunkt'),
         T('Before measuring', 'Vor der Messung'), T('Where to measure', 'Wo Sie messen'),
         T('Satellite images from Sentinel-2 divide each field into zones and show you where to measure.',
           'Satellitenbilder von Sentinel-2 teilen jedes Feld in Zonen und zeigen, wo Sie messen.')),
        ('rate', T('App screen: fertilizer recommendation of 40 kg N per hectare', 'App-Ansicht: Düngeempfehlung von 40 kg N pro Hektar'),
         T('After measuring', 'Nach der Messung'), T('How much to apply', 'Wie viel Sie düngen'),
         T('From the nitrate reading and the weather, the app calculates the nitrogen rate in kg N/ha for each zone, even without internet.',
           'Aus dem Nitratwert und dem Wetter berechnet die App die Stickstoffmenge in kg N/ha für jede Zone, auch ohne Internet.')),
    ],
    'source': T('Map images: Apple Maps. Zones: contains modified Copernicus Sentinel data.',
                'Kartenbilder: Apple Maps. Zonen: enthält modifizierte Copernicus-Sentinel-Daten.'),
}

SEASON = {
    'eyebrow': T('When to measure · winter wheat', 'Wann gemessen wird · Winterweizen'),
    'h2': T('Measure in April and May, adjust the 2nd and 3rd fertilization', 'Im April und Mai messen, 2. und 3. Gabe anpassen'),
    'sub': T('The soil test in winter sets the fertilizer plan. In spring, the sap shows how well the plant is supplied right now.',
             'Die Nmin-Bodenprobe im Winter ist die Grundlage der Düngebedarfsermittlung (DBE). Im Frühjahr zeigt der Pflanzensaft, wie gut der Bestand gerade versorgt ist.'),
    'months': T(['OCT', 'NOV', 'DEC', 'JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN'], ['OKT', 'NOV', 'DEZ', 'JAN', 'FEB', 'MÄR', 'APR', 'MAI', 'JUN']),
    # events above the axis: first month column, number of columns, label
    'events': [(1, 1, T('Sowing', 'Aussaat')), (4, 2, T('Soil test → fertilizer plan', 'Nmin-Bodenprobe → DBE')),
               (6, 1, T('1st fertilization', '1. Gabe')), (7, 1, T('2nd fertilization', '2. Gabe')), (8, 1, T('3rd fertilization', '3. Gabe'))],
    'bar_soil': T('Soil test', 'Bodenprobe'), 'bar_ns': 'NutriSen', 'bar_tag': 'EC 32–39',
    'note': T('Check the plant → adjust the 2nd and 3rd fertilization', 'Pflanze prüfen → 2. und 3. Gabe anpassen'),
    # the same as a list, for phones, screen readers and reader mode: time, text, kind
    'list': [(T('October', 'Oktober'), T('Sowing', 'Aussaat'), ''),
             (T('January and February', 'Januar und Februar'), T('Soil test and fertilizer plan', 'Nmin-Bodenprobe und Düngebedarfsermittlung (DBE)'), 'plan'),
             (T('March', 'März'), T('1st fertilization', '1. Gabe'), ''),
             (T('April and May · EC 32–39', 'April und Mai · EC 32–39'),
              T('NutriSen: check the plant, adjust the 2nd and 3rd fertilization', 'NutriSen: Pflanze prüfen, 2. und 3. Gabe anpassen'), 'ns')],
}

NEED = {
    'eyebrow': T('What you need', 'Was Sie brauchen'),
    'h2': T('Kit once, test strips every season', 'Einmal das Starterkit, jede Saison neue Teststreifen'),
    'items': [  # icon, title, text
        ('kit', T('Starter kit', 'Starterkit'), T('Reader, sap press and case. You buy it once.', 'Messgerät, Saftpresse und Koffer. Sie kaufen es einmal.')),
        ('strip', T('Test strips', 'Teststreifen'), T('For single use, about one strip per hectare and year.', 'Einmal verwendbar, etwa ein Streifen pro Hektar und Jahr.')),
        ('app', T('App', 'App'), T('Shows the zones of your fields and the nitrogen rate for each zone. In testing, launch expected in 2027.',
                                    'Zeigt die Zonen Ihrer Felder und die Stickstoffmenge für jede Zone. In der Testphase, Start für 2027 erwartet.')),
    ],
    'used': T('In the 2025 winter wheat campaign, 100 farmers measured 180 fields with more than 10,000 test strips.',
              'In der Winterweizen-Kampagne 2025 haben 100 Landwirte 180 Felder mit mehr als 10.000 Teststreifen gemessen.'),
}

GAIN = {
    'eyebrow': T('What it brings', 'Was es bringt'),
    'h2': T('Less fertilizer, same or higher yield', 'Weniger Dünger, gleicher oder höherer Ertrag'),
    'items': [  # figure, label
        (T('10–30%', '10–30 %'), T('less fertilizer, about 15% on average', 'weniger Dünger, im Durchschnitt ca. 15 %')),
        (T('€30–90', '30–90 €'), T('saved per hectare, about €45 on average*', 'pro Hektar gespart, im Durchschnitt rund 45 €*')),
        (T('14%', '14 %'), T('more yield in one case, with more nitrogen within the legal limit', 'mehr Ertrag in einem Fall, mit mehr Stickstoff im Rahmen der DBE')),
    ],
    'note': T('*Winter wheat, fertilizer prices 2025–2026: €30/ha for every 10% of fertilizer.',
              '*Winterweizen, Düngemittelpreise 2025–2026: 30 €/ha je 10 % Dünger.'),
    'link': T('See the practice cases', 'Zu den Praxisfällen'),
}
