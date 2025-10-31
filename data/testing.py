import sys, json

infile = sys.argv[1]

mayo_1 = {"word": "mayo", 
          "pos": "noun", 
          "pos_title": "Sustantivo masculino", 
          "lang_code": "es", "lang": "Español", 
          "senses": [{"glosses": ["Según los calendarios juliano y gregoriano, quinto mes del año."], 
                            "raw_tags": ["Meses"], "categories": ["ES:Meses"], "sense_index": "1"}, 
                            {"glosses": ["Árbol adornado en torno al cual danzan los jóvenes en los pueblos de España."], 
                            "sense_index": "2"}, 
                            {"glosses": ["Flores, adornos florales o ramos que los novios ponen en la puerta de la casa de las novias."], 
                            "tags": ["Spain"], 
                            "categories": ["ES:España"], 
                            "sense_index": "3"}, 
                            {"glosses": ["(Icterus dominicensis) Pájaro caribeño de color amarillo."], 
                            "raw_tags": ["Aves"], 
                            "categories": ["ES:Aves"], 
                            "sense_index": "4"}, 
                            {"glosses": ["Música con la que los mozos saludan a sus novias las últimas noches de abril, en los pueblos de España."], 
                            "sense_index": "5"}, 
                            {"glosses": ["Muchacho que acompañaba y servía a la maya, joven elegida por su belleza."], 
                            "tags": ["Spain"], "categories": ["ES:España"], "sense_index": "6"}], 
            "categories": ["ES:Palabras bisílabas", "ES:Palabras llanas", "ES:Palabras provenientes del latín", "ES:Rimas:a.ʃo", "ES:Rimas:a.ʒo", "ES:Rimas:a.ʝo", "ES:Sustantivos", "ES:Sustantivos masculinos", "Español", "Español-Alemán", "Español-Asturiano", "Español-Bretón", "Español-Búlgaro", "Español-Catalán", "Español-Danés", "Español-Esperanto", "Español-Estonio", "Español-Extremeño", "Español-Francés", "Español-Gallego", "Español-Georgiano", "Español-Griego", "Español-Guaraní", "Español-Inglés", "Español-Italiano", "Español-Luxemburgués", "Español-Neerlandés", "Español-Noruego bokmål", "Español-Polaco", "Español-Portugués", "Español-Ruso", "Español-Sardo", "Español-Serbocroata", "Español-Sueco", "Español-Turco", "Español-Uzbeco", "Español-Vasco"], 
            "sounds": [{"ipa": "[ˈma.ʝo]", "raw_tags": ["no sheísta"]}, {"ipa": "[ˈma.ʃo]", "raw_tags": ["sheísta"]}, {"ipa": "[ˈma.ʒo]", "raw_tags": ["zheísta"]}, {"note": "para hablantes yeístas", "homophone": "mallo"}, {"rhymes": "a.ʝo, a.ʒo, a.ʃo"}], 
            "translations": [{"word": "Mai", "lang_code": "de", "lang": "Alemán", "sense_index": "1", "tags": ["masculine"]}, {"word": "Wonnemond", "lang_code": "de", "lang": "Alemán", "sense_index": "1", "tags": ["masculine"]}, {"word": "mayu", "lang_code": "ast", "lang": "Asturiano", "sense_index": "1"}, {"word": "Mae", "lang_code": "br", "lang": "Bretón", "sense_index": "1", "tags": ["masculine"]}, {"word": "май", "lang_code": "bg", "lang": "Búlgaro", "sense_index": "1"}, {"word": "maig", "lang_code": "ca", "lang": "Catalán", "sense_index": "1"}, {"word": "svibanj", "lang_code": "sh", "lang": "Serbocroata", "sense_index": "1"}, {"word": "maj", "lang_code": "da", "lang": "Danés", "sense_index": "1", "tags": ["common"]}, {"word": "Majo", "lang_code": "eo", "lang": "Esperanto", "sense_index": "1"}, {"word": "mai", "lang_code": "et", "lang": "Estonio", "sense_index": "1"}, {"word": "mayu", "lang_code": "ext", "lang": "Extremeño", "sense_index": "1"}, {"word": "maiatz", "lang_code": "eu", "lang": "Vasco", "sense_index": "1"}, {"word": "lorail", "lang_code": "eu", "lang": "Vasco", "sense_index": "1"}, {"word": "hostaro", "lang_code": "eu", "lang": "Vasco", "sense_index": "1"}, {"word": "orril", "lang_code": "eu", "lang": "Vasco", "sense_index": "1"}, {"word": "mai", "lang_code": "fr", "lang": "Francés", "sense_index": "1", "tags": ["masculine"]}, {"word": "maio", "lang_code": "gl", "lang": "Gallego", "sense_index": "1"}, {"word": "მაისი", "lang_code": "ka", "lang": "Georgiano", "sense_index": "1"}, {"word": "Μάιος", "lang_code": "el", "lang": "Griego", "sense_index": "1"}, {"word": "jasypo", "lang_code": "gn", "lang": "Guaraní", "sense_index": "1"}, {"word": "May", "lang_code": "en", "lang": "Inglés", "sense_index": "1"}, {"word": "maggio", "lang_code": "it", "lang": "Italiano", "sense_index": "1", "tags": ["masculine"]}, {"word": "Mee", "lang_code": "lb", "lang": "Luxemburgués", "sense_index": "1", "tags": ["masculine"]}, {"word": "mei", "lang_code": "nl", "lang": "Neerlandés", "sense_index": "1", "tags": ["masculine"]}, {"word": "mai", "lang_code": "no", "lang": "Noruego bokmål", "sense_index": "1"}, {"word": "maj", "lang_code": "pl", "lang": "Polaco", "sense_index": "1"}, {"word": "maio", "lang_code": "pt", "lang": "Portugués", "sense_index": "1"}, {"word": "май", "lang_code": "ru", "lang": "Ruso", "sense_index": "1"}, {"word": "màju", "lang_code": "sc", "lang": "Sardo", "sense_index": "1"}, {"word": "maj", "lang_code": "sv", "lang": "Sueco", "sense_index": "1", "tags": ["common"]}, {"word": "mayıs", "lang_code": "tr", "lang": "Turco", "sense_index": "1"}, {"word": "may", "lang_code": "uz", "lang": "Uzbeco", "sense_index": "1"}], 
            "etymology_text": "Del latín Maius, mes de Maia, esposa de Vulcano, hija de Fauno.", 
            "idioms": [{"word": "para mayo", "sense": "Posponer para fecha lejana e indefinida, para las calendas griegas."}, {"word": "Veinticinco de Mayo"}], 
            "synonyms": [{"word": "guainica", "sense_index": "4", "sense": "(Icterus dominicensis) Pájaro caribeño de color amarillo."}, {"word": "maisito", "sense_index": "4", "sense": "(Icterus dominicensis) Pájaro caribeño de color amarillo."}, {"word": "mayito", "sense_index": "4", "sense": "(Icterus dominicensis) Pájaro caribeño de color amarillo."}, {"word": "turpial de sureste", "sense_index": "4", "sense": "(Icterus dominicensis) Pájaro caribeño de color amarillo."}], 
            "proverbs": [{"word": "cuando marzo mayea, mayo marcea"}, {"word": "hasta el 40 de mayo no te quites el sayo"}], 
            "tags": ["masculine"], 
            "extra_sounds": {"acentuación": "llana", "longitud silábica": "bisílaba"},
            "forms": [{"form": "mayos", "tags": ["plural"]}], 
            "hyphenations": [{"parts": ["ma", "yo"]}]}

mayo_2 =    {"word": "mayo", 
            "pos": "noun", 
            "pos_title": "Sustantivo femenino", 
            "lang_code": "es", "lang": "Español", 
            "senses": [{"glosses": ["Apócope de mayonesa."], 
                    "raw_tags": ["Gastronomía"], 
                    "tags": ["Argentina", "Chile", "colloquial"], 
                    "categories": ["ES:Argentina", "ES:Chile", "ES:Gastronomía", "ES:Términos coloquiales"], 
                    "sense_index": "1"}], 
            "categories": ["ES:Palabras bisílabas", 
                    "ES:Palabras formadas por acortamiento", "ES:Palabras llanas", 
                    "ES:Rimas:a.ʃo", "ES:Rimas:a.ʒo", "ES:Rimas:a.ʝo", "ES:Sustantivos", 
                    "ES:Sustantivos femeninos", "Español", "Español-Inglés"], 
            "sounds": [{"ipa": "[ˈma.ʝo]", "raw_tags": ["no sheísta"]}, {"ipa": "[ˈma.ʃo]", "raw_tags": ["sheísta"]}, {"ipa": "[ˈma.ʒo]", "raw_tags": ["zheísta"]}, {"note": "para hablantes yeístas", "homophone": "mallo"}, {"rhymes": "a.ʝo, a.ʒo, a.ʃo"}], 
            "translations": [{"word": "mayo", "lang_code": "en", "lang": "Inglés", "sense_index": "1"}], 
            "etymology_text": "Acortamiento (apócope) de mayonesa.", 
            "tags": ["feminine"], "raw_tags": ["singularia tantum"], 
            "extra_sounds": {"acentuación": "llana", "longitud silábica": "bisílaba"}, 
            "hyphenations": [{"parts": ["ma", "yo"]}]}


## Structure of our jsonl:
# word
# pos (part of speech)
# pos_title
# lang_code
# senses : [{}]
# categories
# sounds
# translations
# etymology_text
# idioms (not all have this)
# synonyms (not all)
# proverbs (not all)
# tags
# extra_sounds
# forms (not all)
# hyphenations

with open(infile, 'r', encoding='utf-8') as fin:
    line = fin.readline()
    entry = json.loads(line)
    print(entry['lang']) #Español
    print(entry.get(""))
