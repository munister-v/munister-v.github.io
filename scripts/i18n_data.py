# English source string -> (Italian, French, German).
# Keys are the whitespace-collapsed text of one text node or one meta attribute.
# Proper names, product names, domains, paper titles and article titles stay as they are.
T = {
# EPRIS card and card buttons on the home page
"One journal. Seven ways in.": ("Una rivista. Sette porte d’ingresso.", "Une revue. Sept façons d’y entrer.", "Ein Magazin. Sieben Wege hinein."),
"Bellapp": ("Bellapp", "Bellapp", "Bellapp"),
"Apps for business. From €400.": ("App per le aziende. Da 400 €.", "Applications pour les entreprises. Dès 400 €.", "Apps für Unternehmen. Ab 400 €."),
"Bellapp in the browser, a heron over the city at night, and its automation scheme on an iPhone": (
    "Bellapp nel browser, un airone sulla città di notte, e il suo schema di automazione su un iPhone",
    "Bellapp dans le navigateur, un héron au-dessus de la ville la nuit, et son schéma d’automatisation sur un iPhone",
    "Bellapp im Browser, ein Reiher über der nächtlichen Stadt, und sein Automatisierungsschema auf einem iPhone"),
"Saint Agnes": ("Saint Agnes", "Saint Agnes", "Saint Agnes"),
"A fashion shop like a magazine cover.": ("Un negozio di moda come la copertina di una rivista.", "Une boutique de mode comme une couverture de magazine.", "Ein Modeshop wie ein Magazincover."),
"Something about me": ("Qualcosa su di me", "Un peu de moi", "Etwas über mich"),
"Watch": ("Guarda", "Regarder", "Ansehen"),
"Open the shop": ("Apri il negozio", "Voir la boutique", "Shop öffnen"),
"Saint Agnes, an online fashion shop whose first screen is a magazine cover: a model between the giant letters of the name, in the browser and on an iPhone": (
    "Saint Agnes, un negozio di moda online che si apre come la copertina di una rivista: una modella tra le lettere giganti del nome, nel browser e su un iPhone",
    "Saint Agnes, une boutique de mode en ligne qui s’ouvre comme une couverture de magazine : une silhouette entre les lettres géantes du nom, dans le navigateur et sur un iPhone",
    "Saint Agnes, ein Online-Modeshop, der wie ein Magazincover beginnt: ein Model zwischen den riesigen Buchstaben des Namens, im Browser und auf einem iPhone"),
"Open the catalogue": ("Apri il catalogo", "Ouvrir le catalogue", "Katalog öffnen"),
'EPRIS Journal in the browser, its winter issue on an iPhone, and the messenger Teleepris': ('EPRIS Journal nel browser, il suo numero invernale su un iPhone e il messenger Teleepris', 'EPRIS Journal dans le navigateur, son numéro d’hiver sur un iPhone et la messagerie Teleepris', 'EPRIS Journal im Browser, seine Winterausgabe auf einem iPhone, dazu der Messenger Teleepris'),
'Cassiopeia on two iPhones: the map of exhibitions and the Milan feed': ('Cassiopeia su due iPhone: la mappa delle mostre e il feed di Milano', 'Cassiopeia sur deux iPhone : la carte des expositions et le fil de Milan', 'Cassiopeia auf zwei iPhones: die Karte der Ausstellungen und der Feed für Mailand'),
'TeachEd on an iPhone, with its mascot Teach beside it': ('TeachEd su un iPhone, accanto la mascotte Teach', 'TeachEd sur un iPhone, à côté la mascotte Teach', 'TeachEd auf einem iPhone, daneben das Maskottchen Teach'),
'TaxTech on an iPhone and Lupo, the bank’s laughing wolf cub, holding on to its edge': ('TaxTech su un iPhone e Lupo, il lupetto della banca, che ride aggrappato al bordo', 'TaxTech sur un iPhone et Lupo, le louveteau de la banque, qui rit en s’agrippant au bord', 'TaxTech auf einem iPhone und Lupo, der lachende Wolfswelpe der Bank, der sich am Rand festhält'),
'A ruby and diamond ring on a hand': ('Un anello con rubino e diamanti su una mano', 'Une bague en rubis et diamants sur une main', 'Ein Ring mit Rubin und Diamanten an einer Hand'),
'Architectura on two iPhones: the Pantheon and a plate of the Palazzo Pubblico in Siena': ('Architectura su due iPhone: il Pantheon e una tavola del Palazzo Pubblico di Siena', 'Architectura sur deux iPhone : le Panthéon et une planche du Palazzo Pubblico de Sienne', 'Architectura auf zwei iPhones: das Pantheon und eine Tafel des Palazzo Pubblico in Siena'),
'An article in EPRIS Journal: a candlelit painting by Georges de La Tour': ('Un articolo di EPRIS Journal: un dipinto a lume di candela di Georges de La Tour', 'Un article d’EPRIS Journal : un tableau à la chandelle de Georges de La Tour', 'Ein Artikel im EPRIS Journal: ein Gemälde bei Kerzenlicht von Georges de La Tour'),
'EPRIS Journal on an iPhone': ('EPRIS Journal su un iPhone', 'EPRIS Journal sur un iPhone', 'EPRIS Journal auf einem iPhone'),
'The front page of EPRIS Daily': ('La prima pagina di EPRIS Daily', 'La page d’accueil d’EPRIS Daily', 'Die Startseite von EPRIS Daily'),
'EPRIS Museum: a wall of paintings': ('EPRIS Museum: una parete di dipinti', 'EPRIS Museum : un mur de tableaux', 'EPRIS Museum: eine Wand mit Gemälden'),
'EPRIS go: a search for Hokusai': ('EPRIS go: una ricerca su Hokusai', 'EPRIS go : une recherche sur Hokusai', 'EPRIS go: eine Suche nach Hokusai'),
'Covers of special issues by EPRIS Publishing': ('Copertine dei numeri speciali di EPRIS Publishing', 'Couvertures des numéros spéciaux d’EPRIS Publishing', 'Cover der Sonderausgaben von EPRIS Publishing'),
'Cassiopeia and EPRIS Journal, the platform behind EPRIS Studio, on three iPhones': ('Cassiopeia ed EPRIS Journal, la piattaforma di EPRIS Studio, su tre iPhone', 'Cassiopeia et EPRIS Journal, la plateforme d’EPRIS Studio, sur trois iPhone', 'Cassiopeia und EPRIS Journal, die Plattform von EPRIS Studio, auf drei iPhones'),
'MIST Diamond Jewellery on an iPhone': ('MIST Diamond Jewellery su un iPhone', 'MIST Diamond Jewellery sur un iPhone', 'MIST Diamond Jewellery auf einem iPhone'),
'AM Publishing on an iPhone': ('AM Publishing su un iPhone', 'AM Publishing sur un iPhone', 'AM Publishing auf einem iPhone'),
"Visit the site": ("Visita il sito", "Voir le site", "Website öffnen"),
'Teleepris in the browser, with a painting by Vermeer, and on an iPhone, with a plan for an exhibition': ('Teleepris nel browser, con un dipinto di Vermeer, e su iPhone, con il piano per una mostra', 'Teleepris dans le navigateur, avec un tableau de Vermeer, et sur iPhone, avec un projet d’exposition', 'Teleepris im Browser, mit einem Gemälde von Vermeer, und auf dem iPhone, mit einem Plan für eine Ausstellung'),
'EPRIS Museum: the title and the home page of museum.eprisjournal.com': ('EPRIS Museum: il titolo e la home page di museum.eprisjournal.com', 'EPRIS Museum : le titre et la page d’accueil de museum.eprisjournal.com', 'EPRIS Museum: der Titel und die Startseite von museum.eprisjournal.com'),
'EPRIS Journal: the title and the home page of eprisjournal.com': ('EPRIS Journal: il titolo e la home page di eprisjournal.com', 'EPRIS Journal : le titre et la page d’accueil de eprisjournal.com', 'EPRIS Journal: der Titel und die Startseite von eprisjournal.com'),
'EPRIS Daily: the title and the home page of daily.eprisjournal.com': ('EPRIS Daily: il titolo e la home page di daily.eprisjournal.com', 'EPRIS Daily : le titre et la page d’accueil de daily.eprisjournal.com', 'EPRIS Daily: der Titel und die Startseite von daily.eprisjournal.com'),
'Daily edition': ('Edizione quotidiana', 'Édition quotidienne', 'Tägliche Ausgabe'),
'The daily edition of EPRIS Journal: one short piece on art, architecture or design every day, in English.': ('L’edizione quotidiana di EPRIS Journal: ogni giorno un breve pezzo su arte, architettura o design, in inglese.', 'L’édition quotidienne d’EPRIS Journal : chaque jour, un court texte sur l’art, l’architecture ou le design, en anglais.', 'Die tägliche Ausgabe von EPRIS Journal: jeden Tag ein kurzer Text über Kunst, Architektur oder Design, auf Englisch.'),
'EPRIS Publishing: covers of eight special issues with the guests’ names': ('EPRIS Publishing: le copertine di otto numeri speciali con i nomi degli ospiti', 'EPRIS Publishing : les couvertures de huit numéros spéciaux avec le nom des invités', 'EPRIS Publishing: die Cover von acht Sonderausgaben mit den Namen der Gäste'),
'EPRIS Studio: the title and the home page of studio.eprisjournal.com': ('EPRIS Studio: il titolo e la home page di studio.eprisjournal.com', 'EPRIS Studio : le titre et la page d’accueil de studio.eprisjournal.com', 'EPRIS Studio: der Titel und die Startseite von studio.eprisjournal.com'),
"View the certificate": ("Vedi il certificato", "Voir le certificat", "Zertifikat ansehen"),
# ---- shared chrome -------------------------------------------------------
"Skip to content": ("Vai al contenuto", "Aller au contenu", "Zum Inhalt springen"),
"Work": ("Lavori", "Réalisations", "Arbeiten"),
"Research": ("Ricerca", "Recherche", "Forschung"),
"Writing": ("Scritti", "Écrits", "Texte"),
"CV": ("CV", "CV", "Lebenslauf"),
"Contact": ("Contatti", "Contact", "Kontakt"),
"Email me": ("Scrivimi", "Écrivez-moi", "E-Mail schreiben"),
"Full CV": ("CV completo", "CV complet", "Voller Lebenslauf"),
"Start a conversation": ("Iniziamo a parlare", "Engager la conversation", "Gespräch beginnen"),
"Start a conversation…": ("Iniziamo a parlare…", "Engager la conversation…", "Gespräch beginnen…"),
"See the work": ("Vedi i lavori", "Voir les réalisations", "Arbeiten ansehen"),
"Back to the practice": ("Torna alla pratica", "Retour à la pratique", "Zurück zur Praxis"),

# ---- home: meta -----------------------------------------------------------
"Viacheslav Munister · Product architect, iOS and web developer": (
    "Viacheslav Munister · Architetto di prodotto, sviluppatore iOS e web",
    "Viacheslav Munister · Architecte produit, développeur iOS et web",
    "Viacheslav Munister · Produktarchitekt, iOS- und Webentwickler"),
"Viacheslav Munister: product architect, iOS and web developer, researcher. 10 apps on the App Store, web platforms, data systems and 29 peer-reviewed papers.": (
    "Viacheslav Munister: architetto di prodotto, sviluppatore iOS e web, ricercatore. 10 app sull’App Store, piattaforme web, sistemi di dati e 29 articoli scientifici.",
    "Viacheslav Munister : architecte produit, développeur iOS et web, chercheur. 10 applications sur l’App Store, plateformes web et 29 articles évalués par les pairs.",
    "Viacheslav Munister: Produktarchitekt, iOS- und Webentwickler, Forscher. 10 Apps im App Store, Webplattformen, Datensysteme und 29 begutachtete Fachartikel."),
"Ten apps on the App Store, web platforms, data systems and 29 peer-reviewed papers.": (
    "Dieci app sull’App Store, piattaforme web, sistemi di dati e 29 articoli scientifici.",
    "Dix applications sur l’App Store, plateformes web, systèmes de données et 29 articles évalués par les pairs.",
    "Zehn Apps im App Store, Webplattformen, Datensysteme und 29 begutachtete Fachartikel."),
"Viacheslav Munister, product architect, iOS and web developer": (
    "Viacheslav Munister, architetto di prodotto, sviluppatore iOS e web",
    "Viacheslav Munister, architecte produit, développeur iOS et web",
    "Viacheslav Munister, Produktarchitekt, iOS- und Webentwickler"),

# ---- home: opening ----------------------------------------------------------
"Digital systems for research, publishing and operations.": (
    "Sistemi digitali per la ricerca, l’editoria e le operazioni.",
    "Des systèmes numériques pour la recherche, l’édition et les opérations.",
    "Digitale Systeme für Forschung, Verlagswesen und Betrieb."),
"A systems approach to": ("Un approccio sistemico a", "Une approche systémique de", "Ein systemischer Ansatz für"),
"#publishing": ("#editoria", "#édition", "#Verlagswesen"),
"#education": ("#formazione", "#éducation", "#Bildung"),
"#retail operations": ("#retail", "#commerce", "#Einzelhandel"),
"#iOS apps": ("#app iOS", "#applications iOS", "#iOS-Apps"),
"#museums": ("#musei", "#musées", "#Museen"),
"#research": ("#ricerca", "#recherche", "#Forschung"),
"#data models": ("#modelli di dati", "#modèles de données", "#Datenmodelle"),
"and": ("e", "et", "und"),
"#integrations": ("#integrazioni", "#intégrations", "#Integrationen"),
"Researcher, product architect and developer. I turn complex workflows into working digital products: from requirements and data models to interfaces, integrations and launch. My practice spans digital banking, encrypted messaging, education, publishing, retail and native iOS apps.": (
    "Ricercatore, product architect e sviluppatore. Trasformo flussi di lavoro complessi in prodotti digitali funzionanti: dai requisiti e dai modelli di dati alle interfacce, alle integrazioni e al lancio. La mia pratica spazia tra banca digitale, messaggistica cifrata, formazione, editoria, commercio e app iOS native.",
    "Chercheur, architecte produit et développeur. Je transforme des processus complexes en produits numériques opérationnels : des besoins et des modèles de données jusqu’aux interfaces, aux intégrations et au lancement. Ma pratique couvre la banque numérique, la messagerie chiffrée, l’éducation, l’édition, le commerce et les applications iOS natives.",
    "Forscher, Produktarchitekt und Entwickler. Ich verwandle komplexe Arbeitsabläufe in funktionierende digitale Produkte: von Anforderungen und Datenmodellen bis zu Oberflächen, Integrationen und Launch. Meine Praxis reicht von digitalem Banking und verschlüsselten Nachrichten über Bildung, Verlagswesen und Handel bis zu nativen iOS-Apps."),

# ---- home: practice ----------------------------------------------------------
"Practice": ("Pratica", "Pratique", "Praxis"),
"Applied systems practice": ("Pratica dei sistemi applicati", "Pratique des systèmes appliqués", "Praxis angewandter Systeme"),
"Selected live systems, each organised around a concrete research or operational problem, a data model and a maintainable delivery path.": (
    "Sistemi attivi selezionati, ciascuno costruito attorno a un problema concreto di ricerca o di operatività, a un modello di dati e a un percorso di rilascio sostenibile.",
    "Une sélection de systèmes en service, chacun organisé autour d’un problème concret de recherche ou d’exploitation, d’un modèle de données et d’une chaîne de livraison maintenable.",
    "Ausgewählte Live-Systeme, jedes um ein konkretes Forschungs- oder Betriebsproblem, ein Datenmodell und einen wartbaren Auslieferungsweg herum gebaut."),
"Designed and built TaxTech, a training bank on a virtual token, together with TaxPay, its own payment page for external shops, where the shop opens a signed session, the buyer confirms on the bank’s hosted page, and the bank reports the result back to the shop and returns the buyer.": (
    "Ho progettato e sviluppato TaxTech, una banca didattica su token virtuale, insieme a TaxPay, la sua pagina di pagamento per negozi esterni, in cui il negozio apre una sessione firmata, l’acquirente conferma sulla pagina ospitata dalla banca e la banca comunica l’esito al negozio e riporta l’acquirente.",
    "J’ai conçu TaxTech, une banque pédagogique sur jeton virtuel, et TaxPay, sa page de paiement pour boutiques externes, où la boutique ouvre une session signée, l’acheteur confirme sur la page de la banque, qui informe la boutique et ramène l’acheteur.",
    "Ich habe TaxTech, eine Lernbank auf einem virtuellen Token, zusammen mit TaxPay entworfen und gebaut, der eigenen Zahlungsseite für externe Shops, und dabei öffnet der Shop eine signierte Sitzung, der Käufer bestätigt auf der gehosteten Seite der Bank, und die Bank meldet das Ergebnis an den Shop zurück und leitet den Käufer weiter."),
"A training digital bank on a virtual token. Flask API, a React web app and a native SwiftUI app for iPhone. Accounts, cards, transfers, deposits and credit run through a payment state machine with idempotency keys, authorization holds and a ledger. A fuzzy fraud engine applies 28 rules in three layers (the transaction, the sender’s history, the transfer graph) and online payments are confirmed with a 3-D Secure code. Passkeys and Sign in with Apple. Receipts and statements are PDFs with a verification code derived by HMAC, a QR and a public page that checks them against record hashes. More than 150 automated backend tests.": (
    "Una banca digitale didattica su token virtuale. API Flask, app web React e app nativa SwiftUI per iPhone. Conti, carte, bonifici, depositi e credito passano per una macchina a stati dei pagamenti con chiavi di idempotenza, blocchi di autorizzazione e un libro mastro. Un motore antifrode fuzzy applica 28 regole su tre livelli (l’operazione, lo storico del mittente, il grafo dei bonifici) e i pagamenti online si confermano con un codice 3-D Secure. Passkey e Accedi con Apple. Ricevute ed estratti conto sono PDF con un codice di verifica derivato da HMAC, un QR e una pagina pubblica che li confronta con gli hash dei record. Oltre 150 test automatici del backend.",
    "Une banque numérique pédagogique sur jeton virtuel. API Flask, application web React et application native SwiftUI pour iPhone. Comptes, cartes, virements, dépôts et crédit passent par une machine à états de paiement avec clés d’idempotence, retenues d’autorisation et grand livre. Un moteur antifraude flou applique 28 règles en trois couches (l’opération, l’historique de l’émetteur, le graphe des virements) et les paiements en ligne sont confirmés par un code 3-D Secure. Les reçus et relevés sont des PDF avec un code de vérification dérivé par HMAC, un QR et une page publique qui les compare aux empreintes des enregistrements. Plus de 150 tests automatisés du backend.",
    "Eine digitale Lernbank auf einem virtuellen Token. Flask-API, eine React-Web-App und eine native SwiftUI-App für das iPhone. Konten, Karten, Überweisungen, Einlagen und Kredit laufen über einen Zahlungs-Zustandsautomaten mit Idempotenzschlüsseln, Autorisierungssperren und einem Hauptbuch. Eine Fuzzy-Betrugserkennung wendet 28 Regeln in drei Schichten an (die Transaktion, der Verlauf des Absenders, der Überweisungsgraph), Online-Zahlungen werden mit einem 3-D-Secure-Code bestätigt. Passkeys und Anmeldung mit Apple. Belege und Kontoauszüge sind PDFs mit einem per HMAC abgeleiteten Prüfcode, einem QR-Code und einer öffentlichen Seite, die sie mit den Datensatz-Hashes abgleicht. Mehr als 150 automatisierte Backend-Tests."),
"TaxTech’s own payment page for external shops. The shop opens a session server to server, signed with HMAC-SHA256 and a timestamp inside a five-minute window. The buyer lands on a hosted page with the basket and the amount, signs in and pays in one tap. The bank then notifies the shop and returns the buyer, and the shop also checks the session status with a signed request in case the callback is lost. Sessions last 30 minutes, matching the shop’s reservation of goods; refunds on cancelled orders go back through the bank and are idempotent.": (
    "La pagina di pagamento di TaxTech per i negozi esterni. Il negozio apre una sessione da server a server, firmata con HMAC-SHA256 e un timestamp entro una finestra di cinque minuti. L’acquirente arriva su una pagina ospitata con il carrello e l’importo, accede e paga con un tocco. Poi la banca avvisa il negozio e riporta l’acquirente, e il negozio verifica anche lo stato della sessione con una richiesta firmata nel caso la notifica vada persa. Le sessioni durano 30 minuti, quanto la riserva della merce nel negozio; i rimborsi degli ordini annullati tornano tramite la banca e sono idempotenti.",
    "La page de paiement propre à TaxTech pour les boutiques externes. La boutique ouvre une session de serveur à serveur, signée en HMAC-SHA256 avec un horodatage dans une fenêtre de cinq minutes. L’acheteur arrive sur une page hébergée avec le panier et le montant, se connecte et paie en un geste. La banque prévient ensuite la boutique et ramène l’acheteur, et la boutique vérifie aussi l’état de la session par une requête signée au cas où le rappel serait perdu. Les sessions durent 30 minutes, comme la réservation des articles ; les remboursements repassent par la banque, de façon idempotente.",
    "Die eigene Zahlungsseite von TaxTech für externe Shops. Der Shop öffnet eine Sitzung von Server zu Server, signiert mit HMAC-SHA256 und einem Zeitstempel innerhalb eines Fünf-Minuten-Fensters. Der Käufer landet auf einer gehosteten Seite mit Warenkorb und Betrag, meldet sich an und zahlt mit einem Fingertipp. Danach benachrichtigt die Bank den Shop und führt den Käufer zurück, und der Shop prüft den Sitzungsstatus zusätzlich mit einer signierten Anfrage, falls der Rückruf verloren geht. Sitzungen dauern 30 Minuten, so lange wie die Reservierung der Ware im Shop; Erstattungen stornierter Bestellungen laufen idempotent über die Bank."),
"An online shop of branded clothing and footwear on Next.js, React and TypeScript over PostgreSQL, with a back office and a small ERP in the same application: catalogue, offers with sizes and stock, price-list import, orders, customers and accounting. Each size carries its own stock; checkout validates contacts and delivery on the client and the server; payment goes through TaxPay, and the catalogue and orders are synchronised with the TaxTech bank and its iPhone app.": (
    "Un negozio online di abbigliamento e calzature di marca su Next.js, React e TypeScript con PostgreSQL, con back office e un piccolo ERP nella stessa applicazione: catalogo, offerte con taglie e giacenze, importazione dei listini, ordini, clienti e contabilità. Ogni taglia ha la propria giacenza; il checkout convalida contatti e consegna sul client e sul server; il pagamento passa per TaxPay e catalogo e ordini sono sincronizzati con la banca TaxTech e la sua app per iPhone.",
    "Une boutique en ligne de vêtements et chaussures de marque sur Next.js, React et TypeScript avec PostgreSQL, avec back-office et petit ERP dans la même application : catalogue, offres avec tailles et stocks, import des tarifs, commandes, clients, comptabilité. Chaque taille a son propre stock ; le paiement valide les contacts et la livraison côté client et côté serveur ; le règlement passe par TaxPay, et le catalogue et les commandes sont synchronisés avec la banque TaxTech et son application iPhone.",
    "Ein Online-Shop für Marken-Kleidung und -Schuhe auf Next.js, React und TypeScript über PostgreSQL, mit Backoffice und einem kleinen ERP in derselben Anwendung: Katalog, Angebote mit Größen und Beständen, Preislistenimport, Bestellungen, Kunden und Buchhaltung. Jede Größe hat ihren eigenen Bestand; der Checkout prüft Kontakt und Lieferung auf Client und Server; bezahlt wird über TaxPay, und Katalog und Bestellungen werden mit der TaxTech-Bank und ihrer iPhone-App synchronisiert."),
"web · iOS · 2026": (
    "web · iOS · 2026",
    "web · iOS · 2026",
    "web · iOS · 2026"),
"payments · 2026": (
    "pagamenti · 2026",
    "paiements · 2026",
    "Zahlungen · 2026"),
"web · retail · 2026": (
    "web · retail · 2026",
    "web · commerce · 2026",
    "Web · Handel · 2026"),
"Coming soon": ("Prossimamente", "Bientôt disponible", "Demnächst"),
"Online shop": ("Negozio online", "Boutique en ligne", "Online-Shop"),
"Digital bank · iOS and web": ("Banca digitale · iOS e web", "Banque numérique · iOS et web", "Digitalbank · iOS und Web"),
"More work": ("Altri lavori", "Autres travaux", "Weitere Arbeiten"),
"Learning platform · App Store": ("Piattaforma di apprendimento · App Store", "Plateforme d’apprentissage · App Store", "Lernplattform · App Store"),
"Jewellery atelier": ("Atelier di gioielli", "Atelier de joaillerie", "Schmuckatelier"),
"Publishing · print and web": ("Editoria · stampa e web", "Édition · imprimé et web", "Verlag · Druck und Web"),
"Creative practice · Milan": ("Studio creativo · Milano", "Pratique créative · Milan", "Kreativpraxis · Mailand"),
"Object design · EPRIS Objects": ("Design di oggetti · EPRIS Objects", "Design d’objets · EPRIS Objects", "Objektdesign · EPRIS Objects"),
"Art exhibitions from museums and galleries worldwide: what is on now, every venue on one map, a day planner with walking and transit times, a poster scanner and plans shared with friends. No ads, no tracking.": (
    "Mostre d’arte di musei e gallerie di tutto il mondo: cosa è in corso adesso, ogni sede su un’unica mappa, un pianificatore della giornata con tempi a piedi e coi mezzi, uno scanner di locandine e programmi condivisi con gli amici. Niente pubblicità, niente tracciamento.",
    "Les expositions des musées et galeries du monde entier : ce qui est à l’affiche, chaque lieu sur une seule carte, un planificateur de journée avec trajets à pied et en transports, un scanner d’affiches et des plans partagés avec des amis. Sans publicité, sans suivi.",
    "Kunstausstellungen aus Museen und Galerien weltweit: was gerade läuft, jeder Ort auf einer Karte, ein Tagesplaner mit Geh- und ÖPNV-Zeiten, ein Plakatscanner und mit Freunden geteilte Pläne. Keine Werbung, kein Tracking."),
"A workspace for language teachers: live lesson boards, worksheets, over eighty classroom games, homework and notes on every student. Web, iPhone and iPad; students never pay.": (
    "Uno spazio di lavoro per insegnanti di lingue: lavagne di lezione in tempo reale, schede di lavoro, oltre ottanta giochi per la classe, compiti e note su ogni studente. Web, iPhone e iPad; gli studenti non pagano mai.",
    "Un espace de travail pour les enseignants de langues : tableaux de cours en direct, fiches d’exercices, plus de quatre-vingts jeux de classe, devoirs et notes sur chaque élève. Web, iPhone et iPad ; les élèves ne paient jamais.",
    "Ein Arbeitsplatz für Sprachlehrkräfte: Live-Unterrichtstafeln, Arbeitsblätter, über achtzig Klassenspiele, Hausaufgaben und Notizen zu jedem Lernenden. Web, iPhone und iPad; Lernende zahlen nie."),
"A site for an atelier of lab-grown diamond jewellery: collection rooms with live 3D rings built from the workshop’s own drawings, a catalogue the atelier edits itself, consultation booking, a loyalty club and five languages.": (
    "Il sito di un atelier di gioielli con diamanti coltivati in laboratorio: sale delle collezioni con anelli 3D dal vivo costruiti sui disegni del laboratorio, un catalogo che l’atelier modifica da sé, prenotazione di consulenze, un club fedeltà e cinque lingue.",
    "Le site d’un atelier de joaillerie en diamants de laboratoire : salles de collection avec bagues 3D en direct construites d’après les dessins de l’atelier, un catalogue que l’atelier modifie lui-même, prise de rendez-vous, un club de fidélité et cinq langues.",
    "Eine Website für ein Atelier für Schmuck mit im Labor gezüchteten Diamanten: Kollektionsräume mit live dargestellten 3D-Ringen nach den eigenen Zeichnungen der Werkstatt, ein Katalog, den das Atelier selbst pflegt, Beratungstermine, ein Treueclub und fünf Sprachen."),
"Books, exhibition catalogues, artist albums and special issues, from the manuscript to print. Every issue also opens on the web as a book you can leaf through.": (
    "Libri, cataloghi di mostre, album d’artista e numeri speciali, dal manoscritto alla stampa. Ogni numero si apre anche sul web come un libro da sfogliare.",
    "Livres, catalogues d’exposition, albums d’artistes et numéros spéciaux, du manuscrit à l’impression. Chaque numéro s’ouvre aussi sur le web comme un livre que l’on feuillette.",
    "Bücher, Ausstellungskataloge, Künstleralben und Sonderausgaben, vom Manuskript bis zum Druck. Jede Ausgabe lässt sich auch im Web wie ein Buch durchblättern."),
"An independent practice across art, architecture, design and culture: curatorial and exhibition concepts, art for spaces and editorial work. Based in Milan, working internationally.": (
    "Uno studio indipendente tra arte, architettura, design e cultura: concetti curatoriali e espositivi, arte per gli spazi e lavoro editoriale. Con sede a Milano, attivo a livello internazionale.",
    "Une pratique indépendante entre art, architecture, design et culture : concepts curatoriaux et d’exposition, art pour les espaces et travail éditorial. Basée à Milan, active à l’international.",
    "Eine unabhängige Praxis zwischen Kunst, Architektur, Design und Kultur: kuratorische und Ausstellungskonzepte, Kunst für Räume und redaktionelle Arbeit. Mit Sitz in Mailand, international tätig."),
"A low table carved from one block of travertine, with the owner’s DNA written into it as bent lines: in the stone, in the porcelain and on the glass. Turn the glass and the face ripples; warm it and the code shows.": (
    "Un tavolo basso scolpito da un unico blocco di travertino, con il DNA del proprietario scritto come linee curve: nella pietra, nella porcellana e sul vetro. Ruota il vetro e il volto ondeggia; scaldalo e il codice appare.",
    "Une table basse taillée dans un seul bloc de travertin, où l’ADN du propriétaire est inscrit en lignes courbes : dans la pierre, la porcelaine et le verre. Tournez le verre et le visage ondule ; réchauffez-le et le code apparaît.",
    "Ein niedriger Tisch aus einem einzigen Travertinblock, in den die DNA des Besitzers als gebogene Linien geschrieben ist: im Stein, im Porzellan und im Glas. Dreht man das Glas, wellt sich das Gesicht; wärmt man es, erscheint der Code."),
"A fashion shop with a catalogue by brand, sizes with live stock, quantity limits, delivery terms and one-tap payment with a TaxTech card.": (
    "Un negozio di moda con catalogo per marchio, taglie con giacenze in tempo reale, limiti di quantità, condizioni di consegna e pagamento con un tocco tramite carta TaxTech.",
    "Une boutique de mode avec un catalogue par marque, des tailles au stock en temps réel, des quantités limitées, les conditions de livraison et le paiement en un geste avec une carte TaxTech.",
    "Ein Modeshop mit Katalog nach Marken, Größen mit Live-Bestand, Mengenbegrenzung, Lieferbedingungen und Zahlung mit einem Fingertipp per TaxTech-Karte."),
"A digital bank: account, cards, transfers, deposits, credit and 28 antifraud rules, with every receipt checked by QR.": (
    "Una banca digitale: conto, carte, bonifici, depositi, credito e 28 regole antifrode, con ogni ricevuta verificabile tramite QR.",
    "Une banque numérique : compte, cartes, virements, dépôts, crédit et 28 règles antifraude, chaque reçu étant vérifiable par QR.",
    "Eine Digitalbank: Konto, Karten, Überweisungen, Einlagen, Kredit und 28 Betrugsregeln, jeder Beleg per QR prüfbar."),
"Saint Agnes: the opening screen, three people in autumn coats in front of mountains under the line “Autumn has arrived”": (
    "Saint Agnes: la schermata iniziale, tre persone in cappotti autunnali davanti alle montagne sotto la scritta «Autumn has arrived»",
    "Saint Agnes : l’écran d’ouverture, trois personnes en manteaux d’automne devant des montagnes sous la ligne « Autumn has arrived »",
    "Saint Agnes: der Startbildschirm, drei Personen in Herbstmänteln vor Bergen unter der Zeile „Autumn has arrived“"),
"TaxTech: the opening screen, the Colosseum at night under the line “Pay like Rome” with a bank card and a payment": (
    "TaxTech: la schermata iniziale, il Colosseo di notte sotto la scritta «Pay like Rome» con una carta bancaria e un pagamento",
    "TaxTech : l’écran d’ouverture, le Colisée de nuit sous la ligne « Pay like Rome » avec une carte bancaire et un paiement",
    "TaxTech: der Startbildschirm, das Kolosseum bei Nacht unter der Zeile „Pay like Rome“ mit Bankkarte und Zahlung"),
"Virtual museum": ("Museo virtuale", "Musée virtuel", "Virtuelles Museum"),
"Picture search": ("Ricerca di immagini", "Recherche d’images", "Bildersuche"),
"EPRIS go: the title and a search for Hokusai on go.eprisjournal.com": (
    "EPRIS go: il titolo e una ricerca di Hokusai su go.eprisjournal.com",
    "EPRIS go : le titre et une recherche de Hokusai sur go.eprisjournal.com",
    "EPRIS go: der Titel und eine Suche nach Hokusai auf go.eprisjournal.com"),
"One search across the open collections of The Met, the Rijksmuseum, the Smithsonian, Harvard and seven more museums, Europeana and artists’ own websites. Every picture shows its source and licence.": (
    "Un’unica ricerca nelle collezioni aperte del Met, del Rijksmuseum, dello Smithsonian, di Harvard e di altri sette musei, in Europeana e sui siti degli artisti. Ogni immagine mostra la sua fonte e la sua licenza.",
    "Une seule recherche dans les collections ouvertes du Met, du Rijksmuseum, du Smithsonian, de Harvard et de sept autres musées, dans Europeana et sur les sites des artistes. Chaque image indique sa source et sa licence.",
    "Eine Suche in den offenen Sammlungen des Met, des Rijksmuseum, des Smithsonian, von Harvard und sieben weiteren Museen, in Europeana und auf den Websites der Künstler. Jedes Bild zeigt seine Quelle und Lizenz."),
"A museum without a building: 583 openly licensed works by 360 artists, hung as one route through 40 halls, each shown at its true scale with source and licence.": (
    "Un museo senza edificio: 583 opere con licenza aperta di 360 artisti, disposte come un unico percorso attraverso 40 sale, ciascuna mostrata nella sua scala reale con fonte e licenza.",
    "Un musée sans bâtiment : 583 œuvres sous licence libre de 360 artistes, accrochées en un seul parcours à travers 40 salles, chacune montrée à sa taille réelle avec sa source et sa licence.",
    "Ein Museum ohne Gebäude: 583 offen lizenzierte Werke von 360 Künstlerinnen und Künstlern, als ein einziger Weg durch 40 Säle gehängt, jedes in seinem wahren Maßstab mit Quelle und Lizenz."),
"Retail operations": ("Operazioni retail", "Opérations commerciales", "Einzelhandelsbetrieb"),
"An operations core for a clothing retailer: schema matching, deterministic record linkage and stock kept correct under concurrent writers.": (
    "Il nucleo operativo di un rivenditore di abbigliamento: schema matching, collegamento deterministico dei record e giacenze corrette anche con scritture concorrenti.",
    "Le cœur opérationnel d’un détaillant de vêtements : rapprochement de schémas, liaison déterministe des enregistrements et stocks justes même sous écritures concurrentes.",
    "Der Betriebskern eines Bekleidungshändlers: Schema-Matching, deterministische Datensatzverknüpfung und korrekte Lagerbestände auch bei gleichzeitigen Schreibzugriffen."),
"Learning platform": ("Piattaforma didattica", "Plateforme d’apprentissage", "Lernplattform"),
"A workspace for language teachers that turns plans, video and vocabulary into editable lessons, worksheets and more than thirty classroom games.": (
    "Uno spazio di lavoro per insegnanti di lingue che trasforma piani, video e vocabolario in lezioni modificabili, schede di lavoro e più di trenta giochi per la classe.",
    "Un espace de travail pour les enseignants de langues qui transforme plans, vidéos et vocabulaire en leçons modifiables, fiches d’exercices et plus de trente jeux de classe.",
    "Ein Arbeitsraum für Sprachlehrkräfte, der Pläne, Videos und Vokabeln in bearbeitbare Lektionen, Arbeitsblätter und mehr als dreißig Klassenspiele verwandelt."),
"Editorial platform": ("Piattaforma editoriale", "Plateforme éditoriale", "Redaktionsplattform"),
"An independent journal of architecture, design and visual culture, where every piece carries a digital passport: provenance, review and a path for re-use.": (
    "Una rivista indipendente di architettura, design e cultura visiva, in cui ogni contributo ha un passaporto digitale: provenienza, revisione e un percorso di riutilizzo.",
    "Une revue indépendante d’architecture, de design et de culture visuelle, où chaque article porte un passeport numérique : provenance, relecture et voie de réutilisation.",
    "Eine unabhängige Zeitschrift für Architektur, Design und visuelle Kultur, in der jeder Beitrag einen digitalen Pass trägt: Herkunft, Prüfung und ein Weg zur Wiederverwendung."),
"iOS app · App Store": ("App iOS · App Store", "Application iOS · App Store", "iOS-App · App Store"),
"EPRIS Journal for iPhone and iPad": ("EPRIS Journal per iPhone e iPad", "EPRIS Journal pour iPhone et iPad", "EPRIS Journal für iPhone und iPad"),
"The journal’s native app for iPhone and iPad: essays typeset for the screen, full-screen photography and offline reading. No account, no tracking.": (
    "L’app nativa della rivista per iPhone e iPad: saggi impaginati per lo schermo, fotografia a tutto schermo e lettura offline. Nessun account, nessun tracciamento.",
    "L’application native de la revue pour iPhone et iPad : essais composés pour l’écran, photographie plein écran et lecture hors ligne. Sans compte, sans suivi.",
    "Die native App der Zeitschrift für iPhone und iPad: für den Bildschirm gesetzte Essays, vollflächige Fotografie und Offline-Lesen. Kein Konto, kein Tracking."),
"Architectura – Italy Drawn": ("Architectura – l’Italia disegnata", "Architectura – l’Italie dessinée", "Architectura – Italien gezeichnet"),
"An atlas of Italian architecture drawn line by line: 47 measured plates from Aosta to Sicily, 599 named parts, the live sun of Rome through the Pantheon’s oculus, 3D models and seven courses with exams and diplomas.": (
    "Un atlante dell’architettura italiana disegnato linea per linea: 47 tavole misurate da Aosta alla Sicilia, 599 elementi nominati, il sole vivo di Roma attraverso l’oculo del Pantheon, modelli 3D e sette corsi con esami e diplomi.",
    "Un atlas de l’architecture italienne dessiné trait par trait : 47 planches mesurées d’Aoste à la Sicile, 599 éléments nommés, le soleil de Rome en direct à travers l’oculus du Panthéon, des modèles 3D et sept cours avec examens et diplômes.",
    "Ein Atlas der italienischen Architektur, Linie für Linie gezeichnet: 47 vermessene Tafeln von Aosta bis Sizilien, 599 benannte Bauteile, die lebendige Sonne Roms durch das Opaion des Pantheons, 3D-Modelle und sieben Kurse mit Prüfungen und Diplomen."),
"Irpin City for iPhone": ("Irpin City per iPhone", "Irpin City pour iPhone", "Irpin City für iPhone"),
"An independent guide to Irpin: trains and minibuses, a 3D map with shelters, air raid alerts, DTEK outages, utilities and 50 routes. Free; your data stays on the phone.": (
    "Una guida indipendente a Irpin: treni e marshrutke, una mappa 3D con rifugi, allarmi aerei, interruzioni DTEK, utenze e 50 percorsi. Gratuita; i dati restano sul telefono.",
    "Un guide indépendant d’Irpin : trains et marchroutkas, une carte 3D avec abris, alertes aériennes, coupures DTEK, services et 50 itinéraires. Gratuit ; vos données restent sur le téléphone.",
    "Ein unabhängiger Führer durch Irpin: Züge und Marschrutkas, eine 3D-Karte mit Schutzräumen, Luftalarme, DTEK-Ausfälle, Versorgung und 50 Routen. Kostenlos; Ihre Daten bleiben auf dem Telefon."),
"AM Publishing for iPhone": ("AM Publishing per iPhone", "AM Publishing pour iPhone", "AM Publishing für iPhone"),
"The publisher’s app: the catalogue with covers and excerpts, a literary workshop with quizzes, events in Berlin and a reader’s card with points and medals. Free; reader data stays on the device.": (
    "L’app della casa editrice: il catalogo con copertine ed estratti, un laboratorio letterario con quiz, eventi a Berlino e una tessera del lettore con punti e medaglie. Gratuita; i dati del lettore restano sul dispositivo.",
    "L’application de la maison d’édition : le catalogue avec couvertures et extraits, un atelier littéraire avec quiz, des événements à Berlin et une carte de lecteur avec points et médailles. Gratuite ; les données du lecteur restent sur l’appareil.",
    "Die App des Verlags: der Katalog mit Covern und Leseproben, eine Literaturwerkstatt mit Quizfragen, Veranstaltungen in Berlin und ein Leserausweis mit Punkten und Medaillen. Kostenlos; die Leserdaten bleiben auf dem Gerät."),
"The atelier’s app for lab-grown diamond jewellery: every ring, tennis bracelet and necklace turned in 3D, a configurator that sends your design to the atelier, private consultation booking and a MIST Club card. Free; an account is optional.": (
    "L’app dell’atelier di gioielli con diamanti coltivati in laboratorio: ogni anello, bracciale tennis e collana da ruotare in 3D, un configuratore che invia il tuo disegno all’atelier, la prenotazione di una consulenza privata e la tessera MIST Club. Gratuita; l’account è facoltativo.",
    "L’application de l’atelier de bijoux en diamants de laboratoire : chaque bague, rivière et collier à faire tourner en 3D, un configurateur qui envoie votre création à l’atelier, la réservation d’une consultation privée et la carte MIST Club. Gratuite ; le compte est facultatif.",
    "Die App des Ateliers für Schmuck mit im Labor gezüchteten Diamanten: jeder Ring, jedes Tennisarmband und jede Kette in 3D drehbar, ein Konfigurator, der Ihren Entwurf an das Atelier sendet, private Beratungstermine und eine MIST-Club-Karte. Kostenlos; ein Konto ist optional."),
"Novel · free to read": ("Romanzo · da leggere gratis", "Roman · à lire gratuitement", "Roman · kostenlos zu lesen"),
"My novel of 1922: an empire has ended and the people who believed in it flee by sea, until the ship breaks on a coast that was never empty. Free to download as PDF and EPUB.": (
    "Il mio romanzo del 1922: un impero è finito e chi ci credeva fugge per mare, finché la nave non si spezza su una costa che non è mai stata vuota. Da scaricare gratis in PDF ed EPUB.",
    "Mon roman de 1922 : un empire a pris fin et ceux qui y croyaient fuient par la mer, jusqu’à ce que le navire se brise sur une côte qui n’a jamais été vide. À télécharger gratuitement en PDF et EPUB.",
    "Mein Roman von 1922: Ein Imperium ist zu Ende, und wer an es glaubte, flieht über das Meer, bis das Schiff an einer Küste zerbricht, die nie leer war. Kostenlos als PDF und EPUB herunterladen."),
"Cover of the novel Sunset of the Midnight Sun: a pair of eyes between the words of the title on a pink ground": (
    "Copertina del romanzo Sunset of the Midnight Sun: un paio d’occhi tra le parole del titolo su fondo rosa",
    "Couverture du roman Sunset of the Midnight Sun : une paire d’yeux entre les mots du titre sur fond rose",
    "Cover des Romans Sunset of the Midnight Sun: ein Augenpaar zwischen den Wörtern des Titels auf rosa Grund"),
"Sunset of the Midnight Sun": ("Sunset of the Midnight Sun", "Sunset of the Midnight Sun", "Sunset of the Midnight Sun"),
"Messenger · iOS and web": ("Messenger · iOS e web", "Messagerie · iOS et web", "Messenger · iOS und Web"),
"Direct chats and groups, voice calls, voice notes, files and news channels, with end-to-end encryption you can turn on.": (
    "Chat dirette e gruppi, chiamate vocali, messaggi vocali, file e canali di notizie, con crittografia end-to-end attivabile.",
    "Conversations directes et groupes, appels vocaux, messages vocaux, fichiers et canaux d’actualités, avec un chiffrement de bout en bout à activer.",
    "Direkte Chats und Gruppen, Sprachanrufe, Sprachnachrichten, Dateien und Nachrichtenkanäle, mit zuschaltbarer Ende-zu-Ende-Verschlüsselung."),
"EPRIS Messenger": ("EPRIS Messenger", "EPRIS Messenger", "EPRIS Messenger"),
"Teleepris: the app icon, a blue EPRIS flower on a white tile": (
    "Teleepris: l’icona dell’app, un fiore EPRIS blu su una tessera bianca",
    "Teleepris : l’icône de l’app, une fleur EPRIS bleue sur une tuile blanche",
    "Teleepris: das App-Symbol, eine blaue EPRIS-Blume auf einer weißen Kachel"),
"Registered software · Copyright No. 142485": ("Software registrato · Copyright n. 142485", "Logiciel enregistré · Droit d’auteur n° 142485", "Registrierte Software · Urheberrecht Nr. 142485"),
"Fuzzy Risk Assessment System": ("Sistema di valutazione del rischio fuzzy", "Système d’évaluation floue des risques", "System zur Fuzzy-Risikobewertung"),
"A software complex for intelligent assessment of financial risks built on fuzzy logic and Boolean minimisation. Registered with the Ukrainian National Office of Intellectual Property and Innovation on 12 February 2026; author and sole owner of the economic rights.": (
    "Un complesso software per la valutazione intelligente dei rischi finanziari basato sulla logica fuzzy e sulla minimizzazione booleana. Registrato presso l’Ufficio nazionale ucraino per la proprietà intellettuale e l’innovazione il 12 febbraio 2026; autore e unico titolare dei diritti patrimoniali.",
    "Un ensemble logiciel d’évaluation intelligente des risques financiers fondé sur la logique floue et la minimisation booléenne. Enregistré auprès de l’Office national ukrainien de la propriété intellectuelle et de l’innovation le 12 février 2026 ; auteur et unique titulaire des droits patrimoniaux.",
    "Ein Softwarekomplex zur intelligenten Bewertung finanzieller Risiken auf Grundlage von Fuzzy-Logik und Boolescher Minimierung. Beim Ukrainischen Nationalen Amt für geistiges Eigentum und Innovation am 12. Februar 2026 registriert; Autor und alleiniger Inhaber der wirtschaftlichen Rechte."),
"Certificate No. 142485 · UKRNOIVI": ("Certificato n. 142485 · UKRNOIVI", "Certificat n° 142485 · UKRNOIVI", "Zertifikat Nr. 142485 · UKRNOIVI"),

# ---- home: competencies ----------------------------------------------------
"Competencies": ("Competenze", "Compétences", "Kompetenzen"),
"From problem to working product": ("Dal problema al prodotto funzionante", "Du problème au produit opérationnel", "Vom Problem zum funktionierenden Produkt"),
"Product decisions, hands-on engineering and research, connected across the full delivery cycle.": (
    "Decisioni di prodotto, ingegneria pratica e ricerca, collegate lungo l’intero ciclo di rilascio.",
    "Décisions produit, ingénierie concrète et recherche, reliées sur tout le cycle de livraison.",
    "Produktentscheidungen, praktische Entwicklung und Forschung, verbunden über den gesamten Auslieferungszyklus."),
"Product strategy and requirements": ("Strategia di prodotto e requisiti", "Stratégie produit et besoins", "Produktstrategie und Anforderungen"),
"I break a workflow down into entities, states, roles and invariants, and set priorities and releases against that model. Requirements come out testable: payment state machines, role-based access enforced on the server, personal data kept to the minimum GDPR asks for, and acceptance criteria that turn into automated tests.": (
    "Scompongo un flusso di lavoro in entità, stati, ruoli e invarianti, e su quel modello stabilisco priorità e rilasci. I requisiti ne escono verificabili: macchine a stati per i pagamenti, accesso per ruoli controllato sul server, dati personali ridotti al minimo richiesto dal GDPR e criteri di accettazione che diventano test automatici.",
    "Je décompose un processus en entités, états, rôles et invariants, puis je fixe priorités et versions sur ce modèle. Les besoins en sortent vérifiables : machines à états pour les paiements, accès par rôles contrôlé côté serveur, données personnelles réduites au minimum exigé par le RGPD, critères d’acceptation transformés en tests automatiques.",
    "Ich zerlege einen Arbeitsablauf in Entitäten, Zustände, Rollen und Invarianten und setze Prioritäten und Releases an diesem Modell. So werden Anforderungen prüfbar: Zustandsautomaten für Zahlungen, rollenbasierter Zugriff mit Prüfung auf dem Server, personenbezogene Daten auf das von der DSGVO verlangte Minimum beschränkt und Abnahmekriterien, aus denen automatische Tests werden."),
"System architecture and data": ("Architettura di sistema e dati", "Architecture système et données", "Systemarchitektur und Daten"),
"I design relational models in PostgreSQL, SQLite and Oracle and build services in TypeScript, Python and SQL. Money moves through double-entry ledgers, idempotency keys and authorisation holds, balances stay correct under concurrent writes, and a SHA-256 hash chain exposes any edited record. Import pipelines read SPARQL, Parquet and open registries, map schemas and link matching records.": (
    "Progetto modelli relazionali in PostgreSQL, SQLite e Oracle e costruisco servizi in TypeScript, Python e SQL. Il denaro passa per partita doppia, chiavi di idempotenza e blocchi di autorizzazione, i saldi restano corretti con scritture concorrenti e una catena di hash SHA-256 rivela ogni record modificato. Le pipeline di importazione leggono SPARQL, Parquet e registri aperti, mappano gli schemi e collegano i record corrispondenti.",
    "Je conçois des modèles relationnels dans PostgreSQL, SQLite et Oracle et des services en TypeScript, Python et SQL. L’argent passe par la comptabilité en partie double, des clés d’idempotence et des préautorisations, les soldes restent justes sous écritures concurrentes, et une chaîne de hachage SHA-256 révèle tout enregistrement modifié. Les chaînes d’import lisent SPARQL, Parquet et des registres ouverts, alignent les schémas et relient les enregistrements correspondants.",
    "Ich entwerfe relationale Modelle in PostgreSQL, SQLite und Oracle und baue Dienste in TypeScript, Python und SQL. Geld läuft über doppelte Buchführung, Idempotenzschlüssel und Autorisierungs-Holds, Salden bleiben bei gleichzeitigen Schreibvorgängen korrekt, und eine SHA-256-Hashkette deckt jeden veränderten Datensatz auf. Import-Pipelines lesen SPARQL, Parquet und offene Register, gleichen Schemata ab und verknüpfen passende Datensätze."),
"Algorithms and risk models": ("Algoritmi e modelli di rischio", "Algorithmes et modèles de risque", "Algorithmen und Risikomodelle"),
"TaxTech scores transfers with 28 fuzzy rules: sigmoid, Gaussian and trapezoid membership functions, z-scores, Shannon entropy and the transfer graph, combined by noisy-OR. TeachEd schedules words with SM-2 spaced repetition. EPRIS go finds duplicate pictures by 64-bit perceptual hashes. My registered risk system joins fuzzy logic with Boolean minimisation.": (
    "TaxTech valuta i trasferimenti con 28 regole fuzzy: funzioni di appartenenza sigmoidi, gaussiane e trapezoidali, z-score, entropia di Shannon e grafo dei trasferimenti, combinati con noisy-OR. TeachEd programma il ripasso delle parole con SM-2. EPRIS go trova le immagini doppie con hash percettivi a 64 bit. Il mio sistema di rischio registrato unisce logica fuzzy e minimizzazione booleana.",
    "TaxTech évalue les virements avec 28 règles floues : fonctions d’appartenance sigmoïdes, gaussiennes et trapézoïdales, scores z, entropie de Shannon et graphe des virements, combinés par noisy-OR. TeachEd planifie la révision des mots avec SM-2. EPRIS go repère les images en double par hachage perceptif sur 64 bits. Mon système de risque enregistré associe logique floue et minimisation booléenne.",
    "TaxTech bewertet Überweisungen mit 28 Fuzzy-Regeln: sigmoide, gaußsche und trapezförmige Zugehörigkeitsfunktionen, z-Werte, Shannon-Entropie und der Überweisungsgraph, verbunden durch Noisy-OR. TeachEd plant die Wiederholung von Wörtern mit SM-2. EPRIS go findet doppelte Bilder über perzeptuelle 64-Bit-Hashes. Mein registriertes Risikosystem verbindet Fuzzy-Logik mit boolescher Minimierung."),
"Cryptography and authentication": ("Crittografia e autenticazione", "Cryptographie et authentification", "Kryptografie und Authentifizierung"),
"End-to-end encryption in Teleepris uses ECDH on P-256, HKDF and AES-256-GCM, with private keys sealed by PBKDF2 at 600,000 iterations. I build sign-in on WebAuthn passkeys, TOTP by RFC 6238 and Sign in with Apple. Payment sessions are signed with HMAC-SHA256, data updates with Ed25519, and IBANs are validated by ISO 13616.": (
    "La cifratura end-to-end di Teleepris usa ECDH su P-256, HKDF e AES-256-GCM, con le chiavi private protette da PBKDF2 a 600.000 iterazioni. Costruisco l’accesso su passkey WebAuthn, TOTP secondo RFC 6238 e Accedi con Apple. Le sessioni di pagamento sono firmate con HMAC-SHA256, gli aggiornamenti dei dati con Ed25519, e gli IBAN sono convalidati secondo ISO 13616.",
    "Le chiffrement de bout en bout de Teleepris repose sur ECDH P-256, HKDF et AES-256-GCM, avec des clés privées scellées par PBKDF2 à 600 000 itérations. Je construis la connexion sur les clés d’accès WebAuthn, TOTP selon la RFC 6238 et Se connecter avec Apple. Les sessions de paiement sont signées en HMAC-SHA256, les mises à jour de données en Ed25519, et les IBAN validés selon l’ISO 13616.",
    "Die Ende-zu-Ende-Verschlüsselung von Teleepris nutzt ECDH auf P-256, HKDF und AES-256-GCM; private Schlüssel sind mit PBKDF2 und 600.000 Iterationen versiegelt. Anmeldungen baue ich auf WebAuthn-Passkeys, TOTP nach RFC 6238 und Mit Apple anmelden. Zahlungssitzungen sind mit HMAC-SHA256 signiert, Datenupdates mit Ed25519, und IBANs werden nach ISO 13616 geprüft."),
"Web platforms and interfaces": ("Piattaforme web e interfacce", "Plateformes web et interfaces", "Webplattformen und Oberflächen"),
"I build editorial systems, learning workspaces and 3D scenes with React, Next.js, Three.js and WebGL, or in plain HTML, CSS and JavaScript. Live boards run on WebSockets, calls on WebRTC, jewellery try-on on MediaPipe hand landmarks. Markup carries JSON-LD and hreflang; contrast and keyboard access are checked against WCAG.": (
    "Costruisco sistemi editoriali, spazi di apprendimento e scene 3D con React, Next.js, Three.js e WebGL, oppure in semplice HTML, CSS e JavaScript. Le lavagne dal vivo girano su WebSocket, le chiamate su WebRTC, la prova dei gioielli sui punti della mano di MediaPipe. Il markup porta JSON-LD e hreflang; contrasto e uso da tastiera sono verificati con le WCAG.",
    "Je construis des systèmes éditoriaux, des espaces d’apprentissage et des scènes 3D avec React, Next.js, Three.js et WebGL, ou en simple HTML, CSS et JavaScript. Les tableaux en direct tournent sur WebSocket, les appels sur WebRTC, l’essayage de bijoux sur les repères de main de MediaPipe. Le balisage porte JSON-LD et hreflang ; contraste et usage au clavier sont vérifiés selon les WCAG.",
    "Ich baue Redaktionssysteme, Lernumgebungen und 3D-Szenen mit React, Next.js, Three.js und WebGL oder in schlichtem HTML, CSS und JavaScript. Live-Tafeln laufen über WebSockets, Anrufe über WebRTC, die Schmuckanprobe über die Handpunkte von MediaPipe. Das Markup trägt JSON-LD und hreflang; Kontrast und Tastaturbedienung prüfe ich nach WCAG."),
"Native iOS products": ("Prodotti iOS nativi", "Produits iOS natifs", "Native iOS-Produkte"),
"I develop iPhone and iPad apps in Swift and SwiftUI and take them through App Store review to release; ten are published. Between them they use SwiftData, WidgetKit, Live Activities, App Intents, CallKit, PushKit, MapKit, PassKit and Vision, offline reading and backups encrypted with CryptoKit.": (
    "Sviluppo app per iPhone e iPad in Swift e SwiftUI e le accompagno attraverso la revisione dell’App Store fino al rilascio: dieci sono pubblicate. Tra tutte usano SwiftData, WidgetKit, Live Activities, App Intents, CallKit, PushKit, MapKit, PassKit e Vision, la lettura offline e backup cifrati con CryptoKit.",
    "Je développe des applications iPhone et iPad en Swift et SwiftUI et je les mène, par la validation de l’App Store, jusqu’à la publication : dix sont en ligne. Selon les cas, elles utilisent SwiftData, WidgetKit, Live Activities, App Intents, CallKit, PushKit, MapKit, PassKit et Vision, la lecture hors ligne et des sauvegardes chiffrées avec CryptoKit.",
    "Ich entwickle iPhone- und iPad-Apps in Swift und SwiftUI und führe sie durch die App-Store-Prüfung bis zur Veröffentlichung; zehn sind erschienen. Zusammen nutzen sie SwiftData, WidgetKit, Live-Aktivitäten, App Intents, CallKit, PushKit, MapKit, PassKit und Vision, Offline-Lesen und mit CryptoKit verschlüsselte Backups."),
"AI and content integrations": ("Integrazioni di IA e contenuti", "Intégrations d’IA et de contenus", "KI- und Inhaltsintegrationen"),
"I put language models from Anthropic and OpenAI into editorial and teaching work as controlled steps: answers in JSON Schema, hard limits by CEFR level, provider fallback, spending counted per feature and a person who approves the result. On the device, Apple’s NaturalLanguage embeddings search by meaning. Content comes in through IIIF and crawlers that obey robots.txt (RFC 9309).": (
    "Inserisco i modelli linguistici di Anthropic e OpenAI nel lavoro editoriale e didattico come passaggi controllati: risposte in JSON Schema, limiti rigidi per livello QCER, fornitore di riserva, spesa contata per funzione e una persona che approva il risultato. Sul dispositivo, gli embedding di Apple NaturalLanguage cercano per significato. I contenuti arrivano da IIIF e da crawler che rispettano robots.txt (RFC 9309).",
    "J’intègre les modèles de langage d’Anthropic et d’OpenAI au travail éditorial et pédagogique comme des étapes maîtrisées : réponses en JSON Schema, limites strictes par niveau du CECRL, fournisseur de secours, dépenses comptées par fonction et une personne qui valide le résultat. Sur l’appareil, les vecteurs de mots d’Apple NaturalLanguage cherchent par le sens. Les contenus arrivent par IIIF et par des robots qui respectent robots.txt (RFC 9309).",
    "Ich setze Sprachmodelle von Anthropic und OpenAI in Redaktion und Unterricht als kontrollierte Schritte ein: Antworten nach JSON Schema, harte Grenzen je GER-Niveau, Ausweichanbieter, Kosten pro Funktion erfasst und ein Mensch, der das Ergebnis freigibt. Auf dem Gerät suchen die Wortvektoren von Apple NaturalLanguage nach Bedeutung. Inhalte kommen über IIIF und Crawler, die robots.txt (RFC 9309) beachten."),
"Maps and open data": ("Mappe e dati aperti", "Cartes et données ouvertes", "Karten und offene Daten"),
"I build maps on OpenStreetMap, Overpass and Overture data with MapLibre and MapKit, and move places as GeoJSON and KML. Cassiopeia plans a day of exhibitions by opening hours, walking and transit time, in the right time zone. Irpin City finds the nearest shelter from data kept on the phone.": (
    "Costruisco mappe sui dati di OpenStreetMap, Overpass e Overture con MapLibre e MapKit, e scambio i luoghi in GeoJSON e KML. Cassiopeia pianifica una giornata di mostre in base a orari di apertura, tempi a piedi e con i mezzi, nel fuso orario giusto. Irpin City trova il rifugio più vicino con i dati salvati sul telefono.",
    "Je construis des cartes sur les données d’OpenStreetMap, d’Overpass et d’Overture avec MapLibre et MapKit, et j’échange les lieux en GeoJSON et KML. Cassiopeia planifie une journée d’expositions selon les horaires d’ouverture, la marche et les transports, dans le bon fuseau horaire. Irpin City trouve l’abri le plus proche à partir des données gardées sur le téléphone.",
    "Ich baue Karten auf Daten von OpenStreetMap, Overpass und Overture mit MapLibre und MapKit und tausche Orte als GeoJSON und KML aus. Cassiopeia plant einen Ausstellungstag nach Öffnungszeiten, Fußweg und Nahverkehr in der richtigen Zeitzone. Irpin City findet den nächsten Schutzraum aus Daten, die auf dem Telefon liegen."),
"Deployment and operations": ("Distribuzione e operatività", "Déploiement et exploitation", "Bereitstellung und Betrieb"),
"I run services on Linux with nginx, HTTP/3, TLS, systemd, Docker and GitHub Actions. Servers are hardened with SELinux and fail2ban; the Irpin City services expose Prometheus metrics and OpenTelemetry traces. Encrypted restic backups go off site every night, and a weekly job restores from them to prove they work.": (
    "Gestisco servizi su Linux con nginx, HTTP/3, TLS, systemd, Docker e GitHub Actions. I server sono protetti con SELinux e fail2ban; i servizi di Irpin City espongono metriche Prometheus e tracce OpenTelemetry. I backup cifrati di restic vanno fuori sede ogni notte, e ogni settimana un ripristino di prova ne verifica la validità.",
    "J’exploite des services sous Linux avec nginx, HTTP/3, TLS, systemd, Docker et GitHub Actions. Les serveurs sont durcis avec SELinux et fail2ban ; les services d’Irpin City exposent des métriques Prometheus et des traces OpenTelemetry. Des sauvegardes restic chiffrées partent chaque nuit hors site, et une restauration d’essai les vérifie chaque semaine.",
    "Ich betreibe Dienste unter Linux mit nginx, HTTP/3, TLS, systemd, Docker und GitHub Actions. Die Server sind mit SELinux und fail2ban gehärtet; die Dienste von Irpin City liefern Prometheus-Metriken und OpenTelemetry-Traces. Verschlüsselte restic-Backups gehen jede Nacht an einen anderen Standort, und jede Woche prüft eine Probewiederherstellung, ob sie funktionieren."),
"Testing and verification": ("Test e verifica", "Tests et vérification", "Tests und Nachweise"),
"More than 260 automated tests guard the bank: a repeated request never charges twice, and a crash in mid-transfer never pays twice. TeachEd carries close to 300 test files, among them who may see which board. My open-source tool canarytrace hunts personal-data leaks with canary oracles, fuzzing and mutation analysis.": (
    "Più di 260 test automatici proteggono la banca: una richiesta ripetuta non addebita due volte e un arresto a metà trasferimento non paga due volte. TeachEd conta quasi 300 file di test, anche su chi può vedere quale lavagna. Il mio strumento open source canarytrace cerca fughe di dati personali con marcatori canarino, fuzzing e analisi mutazionale.",
    "Plus de 260 tests automatiques protègent la banque : une requête répétée ne débite pas deux fois, et une panne au milieu d’un virement ne paie pas deux fois. TeachEd compte près de 300 fichiers de test, dont ceux qui vérifient qui voit quel tableau. Mon outil open source canarytrace cherche les fuites de données personnelles par marqueurs canaris, fuzzing et analyse de mutation.",
    "Mehr als 260 automatische Tests sichern die Bank: Eine wiederholte Anfrage bucht nicht doppelt ab, und ein Absturz mitten in der Überweisung zahlt nicht doppelt aus. TeachEd hat knapp 300 Testdateien, auch dazu, wer welche Tafel sehen darf. Mein Open-Source-Werkzeug canarytrace sucht Lecks personenbezogener Daten mit Canary-Markern, Fuzzing und Mutationsanalyse."),
"Editorial work and cultural collections": ("Lavoro editoriale e collezioni culturali", "Travail éditorial et collections culturelles", "Redaktionelle Arbeit und Kultursammlungen"),
"I research, write and edit long-form pieces, conduct interviews and plan issues, from print PDF to web reader. Museum and picture research runs through IIIF and open-access collections; every work keeps its Creative Commons or public-domain status, credit line and source. Articles carry Schema.org data and a digital passport of provenance, review and reuse.": (
    "Faccio ricerca, scrivo e curo testi lunghi, conduco interviste e pianifico i numeri, dal PDF per la stampa al lettore web. La ricerca museale e iconografica passa per IIIF e collezioni ad accesso aperto; ogni opera conserva lo stato Creative Commons o di pubblico dominio, i crediti e la fonte. Gli articoli portano dati Schema.org e un passaporto digitale di provenienza, revisione e riuso.",
    "Je fais des recherches, j’écris et je relis des textes longs, je mène des entretiens et je planifie les numéros, du PDF d’impression au lecteur web. La recherche muséale et iconographique passe par IIIF et les collections en accès libre ; chaque œuvre garde son statut Creative Commons ou domaine public, son crédit et sa source. Les articles portent des données Schema.org et un passeport numérique de provenance, de relecture et de réutilisation.",
    "Ich recherchiere, schreibe und redigiere Langtexte, führe Interviews und plane Ausgaben, vom Druck-PDF bis zum Web-Reader. Museums- und Bildrecherche läuft über IIIF und frei zugängliche Sammlungen; jedes Werk behält seinen Creative-Commons- oder gemeinfreien Status, Nachweis und Quelle. Artikel tragen Schema.org-Daten und einen digitalen Pass zu Herkunft, Prüfung und Weiterverwendung."),
"Applied research and automation": ("Ricerca applicata e automazione", "Recherche appliquée et automatisation", "Angewandte Forschung und Automatisierung"),
"My 29 peer-reviewed papers cover edge and fog computing, industrial IoT, adaptive neuro-fuzzy control, regression analysis, perceptron hardware, computer vision and machine learning in production. A 2026 preprint proposes behaviour analytics on a teaching board where everything is denied until allowed.": (
    "I miei 29 articoli sottoposti a revisione paritaria trattano edge e fog computing, IoT industriale, controllo neuro-fuzzy adattivo, analisi di regressione, percettrone hardware, visione artificiale e machine learning in produzione. Un preprint del 2026 propone un’analisi del comportamento sulla lavagna didattica in cui tutto è vietato finché non è permesso.",
    "Mes 29 articles évalués par les pairs portent sur l’edge et le fog computing, l’IoT industriel, la commande neuro-floue adaptative, l’analyse de régression, le perceptron matériel, la vision par ordinateur et l’apprentissage automatique en production. Un preprint de 2026 propose une analyse des comportements sur un tableau pédagogique où tout est interdit jusqu’à autorisation.",
    "Meine 29 begutachteten Arbeiten behandeln Edge- und Fog-Computing, industrielles IoT, adaptive Neuro-Fuzzy-Regelung, Regressionsanalyse, Perzeptron-Hardware, Computer Vision und maschinelles Lernen in der Produktion. Ein Preprint von 2026 beschreibt Verhaltensanalyse auf einer Lerntafel, bei der alles verboten ist, bis es erlaubt wird."),

# ---- home: research & writing teasers -----------------------------------------
"29 peer-reviewed papers, 2021 to 2026, primarily in Scopus-indexed proceedings. The research informs the practical work above rather than sitting beside it.": (
    "29 articoli sottoposti a revisione paritaria, dal 2021 al 2026, soprattutto in atti indicizzati in Scopus. La ricerca alimenta il lavoro pratico qui sopra, invece di stargli accanto.",
    "29 articles évalués par les pairs, de 2021 à 2026, principalement dans des actes de conférences indexés par Scopus. La recherche nourrit le travail pratique ci-dessus plutôt que de rester à côté.",
    "29 begutachtete Beiträge von 2021 bis 2026, überwiegend in Scopus-indizierten Tagungsbänden. Die Forschung speist die oben gezeigte praktische Arbeit, statt neben ihr zu stehen."),
"Industrial automation and measurement: edge computing and machine learning for decisions made under real constraints.": (
    "Automazione e misurazione industriale: edge computing e machine learning per decisioni prese in condizioni reali.",
    "Automatisation et mesure industrielles : edge computing et apprentissage automatique pour des décisions prises sous contraintes réelles.",
    "Industrielle Automatisierung und Messtechnik: Edge Computing und maschinelles Lernen für Entscheidungen unter realen Randbedingungen."),
"All 29 papers": ("Tutti i 29 articoli", "Les 29 articles", "Alle 29 Beiträge"),
"Editorial": ("Editoriale", "Éditorial", "Redaktion"),
"Read": ("Leggi", "Lire", "Lesen"),
"Most of this work is about making archives, collections and records easier to find, read and reuse.": (
    "Gran parte di questo lavoro consiste nel rendere archivi, collezioni e documenti più facili da trovare, leggere e riutilizzare.",
    "L’essentiel de ce travail consiste à rendre les archives, les collections et les documents plus faciles à trouver, à lire et à réutiliser.",
    "Das meiste dieser Arbeit besteht darin, Archive, Sammlungen und Aufzeichnungen leichter auffindbar, lesbar und wiederverwendbar zu machen."),
"Heritage associations": ("Associazioni per il patrimonio", "Associations du patrimoine", "Vereine für Kulturerbe"),
"Member of two French associations that research cultural heritage and keep it close to lived places and public conversation.": (
    "Membro di due associazioni francesi che studiano il patrimonio culturale e lo tengono vicino ai luoghi vissuti e al dibattito pubblico.",
    "Membre de deux associations françaises qui étudient le patrimoine culturel et le gardent proche des lieux vécus et du débat public.",
    "Mitglied in zwei französischen Vereinen, die Kulturerbe erforschen und es nah an den gelebten Orten und am öffentlichen Gespräch halten."),
"Open to product work and consulting": ("Disponibile per lavoro di prodotto e consulenza", "Ouvert aux missions produit et au conseil", "Offen für Produktarbeit und Beratung"),
"Systems analysis and architecture, operational data models, editorial research infrastructure, ERP, IIoT and edge computing, machine learning and interface prototyping.": (
    "Analisi e architettura dei sistemi, modelli di dati operativi, infrastruttura per la ricerca editoriale, ERP, IIoT ed edge computing, machine learning e prototipazione di interfacce.",
    "Analyse et architecture de systèmes, modèles de données opérationnels, infrastructure de recherche éditoriale, ERP, IIoT et edge computing, apprentissage automatique et prototypage d’interfaces.",
    "Systemanalyse und -architektur, operative Datenmodelle, redaktionelle Forschungsinfrastruktur, ERP, IIoT und Edge Computing, maschinelles Lernen und Oberflächen-Prototyping."),

# ---- research page ------------------------------------------------------------
"Research · Viacheslav Munister": ("Ricerca · Viacheslav Munister", "Recherche · Viacheslav Munister", "Forschung · Viacheslav Munister"),
"29 peer-reviewed papers by Viacheslav Munister, 2021–2026: industrial automation, edge and fog computing, machine learning in measurement. Each with a DOI.": (
    "29 articoli scientifici di Viacheslav Munister, 2021–2026: automazione industriale, edge e fog computing, machine learning nelle misure. Tutti con DOI.",
    "29 articles évalués par les pairs de Viacheslav Munister, 2021–2026 : automatisation industrielle, edge et fog computing, apprentissage automatique. Avec DOI.",
    "29 begutachtete Fachartikel von Viacheslav Munister, 2021–2026: industrielle Automatisierung, Edge und Fog Computing, maschinelles Lernen. Alle mit DOI."),
"Viacheslav Munister · Research on automation and edge computing": (
    "Viacheslav Munister · Ricerca su automazione ed edge computing",
    "Viacheslav Munister · Recherche : automatisation et edge computing",
    "Viacheslav Munister · Forschung zu Automatisierung und Edge Computing"),
"29 peer-reviewed papers, 2021–2026: industrial automation, edge and fog computing, machine learning in measurement systems.": (
    "29 articoli con revisione paritaria, 2021–2026: automazione industriale, edge e fog computing, machine learning nei sistemi di misura.",
    "29 articles évalués par les pairs, 2021–2026 : automatisation industrielle, edge et fog computing, apprentissage automatique dans les systèmes de mesure.",
    "29 begutachtete Beiträge, 2021–2026: industrielle Automatisierung, Edge und Fog Computing, maschinelles Lernen in Messsystemen."),
"Research by Viacheslav Munister": ("Ricerca di Viacheslav Munister", "Recherche de Viacheslav Munister", "Forschung von Viacheslav Munister"),
"Peer-reviewed papers · 2021–2026": ("Articoli con revisione paritaria · 2021–2026", "Articles évalués par les pairs · 2021–2026", "Begutachtete Beiträge · 2021–2026"),
"Applied research in industrial automation and measurement: edge and fog computing, machine learning in production processes, information and measurement systems, and the digital transformation of engineering work. Most appear in Scopus-indexed conference proceedings (AIP Conference Proceedings, IOP and Journal of Physics: Conference Series). Every entry opens at its DOI.": (
    "Ricerca applicata nell’automazione e nella misurazione industriale: edge e fog computing, machine learning nei processi produttivi, sistemi informativi e di misura e trasformazione digitale del lavoro ingegneristico. La maggior parte è pubblicata in atti di convegni indicizzati in Scopus (AIP Conference Proceedings, IOP e Journal of Physics: Conference Series). Ogni voce si apre sul proprio DOI.",
    "Recherche appliquée en automatisation et mesure industrielles : edge et fog computing, apprentissage automatique dans les procédés de production, systèmes d’information et de mesure, et transformation numérique du travail d’ingénierie. La plupart paraissent dans des actes de conférences indexés par Scopus (AIP Conference Proceedings, IOP et Journal of Physics: Conference Series). Chaque entrée s’ouvre sur son DOI.",
    "Angewandte Forschung zu industrieller Automatisierung und Messtechnik: Edge und Fog Computing, maschinelles Lernen in Produktionsprozessen, Informations- und Messsysteme sowie die digitale Transformation der Ingenieurarbeit. Die meisten erscheinen in Scopus-indizierten Tagungsbänden (AIP Conference Proceedings, IOP und Journal of Physics: Conference Series). Jeder Eintrag öffnet sich bei seiner DOI."),
"Publications": ("Pubblicazioni", "Publications", "Veröffentlichungen"),
"Years": ("Anni", "Années", "Jahre"),
"Venues": ("Sedi", "Revues et actes", "Publikationsorte"),
"Main venues": ("Sedi principali", "Principales sources", "Hauptorte"),
"Cited by": ("Citato da", "Cité par", "Zitiert von"),
"1 paper": ("1 articolo", "1 article", "1 Beitrag"),
"2 papers": ("2 articoli", "2 articles", "2 Beiträge"),
"5 papers": ("5 articoli", "5 articles", "5 Beiträge"),
"20 papers": ("20 articoli", "20 articles", "20 Beiträge"),
"9 selected of 70+": ("9 selezionati su 70+", "9 sélectionnés sur plus de 70", "9 ausgewählt von über 70"),
"Independent citations of this work in unrelated research – not self-citations or direct collaborators – drawn from the Semantic Scholar citation graph, the same index behind Google Scholar and Scopus records. Selected for reach: a peer-reviewed journal, a different field, a different continent.": (
    "Citazioni indipendenti di questo lavoro in ricerche non collegate – non autocitazioni né collaboratori diretti – tratte dal grafo delle citazioni di Semantic Scholar, lo stesso indice che sta dietro Google Scholar e Scopus. Selezionate per portata: una rivista con revisione paritaria, un altro campo, un altro continente.",
    "Citations indépendantes de ce travail dans des recherches sans lien – ni autocitations ni collaborateurs directs – tirées du graphe de citations de Semantic Scholar, le même index que celui de Google Scholar et de Scopus. Choisies pour leur portée : une revue à comité de lecture, un autre domaine, un autre continent.",
    "Unabhängige Zitierungen dieser Arbeit in fremder Forschung – keine Selbstzitate und keine direkten Mitarbeitenden – aus dem Zitationsgraphen von Semantic Scholar, demselben Index, der hinter Google Scholar und Scopus steht. Nach Reichweite ausgewählt: eine begutachtete Zeitschrift, ein anderes Fach, ein anderer Kontinent."),
"Collaboration and review": ("Collaborazione e revisione", "Collaboration et relecture", "Zusammenarbeit und Begutachtung"),
"Open to joint research in industrial automation, edge computing and applied machine learning.": (
    "Disponibile a ricerche congiunte in automazione industriale, edge computing e machine learning applicato.",
    "Ouvert à des recherches conjointes en automatisation industrielle, edge computing et apprentissage automatique appliqué.",
    "Offen für gemeinsame Forschung zu industrieller Automatisierung, Edge Computing und angewandtem maschinellem Lernen."),

# ---- cv page ------------------------------------------------------------------
"Viacheslav Munister · CV": ("Viacheslav Munister · CV", "Viacheslav Munister · CV", "Viacheslav Munister · Lebenslauf"),
"Viacheslav Munister · CV: product, writing, iOS development": (
    "Viacheslav Munister · CV: prodotto, scrittura, sviluppo iOS",
    "Viacheslav Munister · CV : produit, écriture, développement iOS",
    "Viacheslav Munister · Lebenslauf: Produkt, Texte, iOS-Entwicklung"),
"CV of Viacheslav Munister: writer, heritage researcher and digital maker working across archives, editorial systems, digital art and product delivery.": (
    "CV di Viacheslav Munister: autore, ricercatore del patrimonio e creatore digitale tra archivi, sistemi editoriali, arte digitale e sviluppo di prodotto.",
    "CV de Viacheslav Munister : auteur, chercheur en patrimoine et créateur numérique entre archives, systèmes éditoriaux, art numérique et développement de produit.",
    "Lebenslauf von Viacheslav Munister: Autor, Kulturerbe-Forscher und digitaler Macher zwischen Archiven, Redaktionssystemen, digitaler Kunst und Produktentwicklung."),
"Writer, editor and heritage researcher working across long-form journalism, museum curation, editorial systems and product delivery.": (
    "Autore, editor e ricercatore del patrimonio tra giornalismo di approfondimento, curatela museale, sistemi editoriali e sviluppo di prodotto.",
    "Auteur, rédacteur et chercheur en patrimoine entre journalisme de fond, curation muséale, systèmes éditoriaux et développement de produit.",
    "Autor, Redakteur und Kulturerbe-Forscher zwischen Langform-Journalismus, Museumskuration, Redaktionssystemen und Produktentwicklung."),
"Viacheslav Munister": ("Viacheslav Munister", "Viacheslav Munister", "Viacheslav Munister"),
"← munister.com": ("← munister.com", "← munister.com", "← munister.com"),
"Save as PDF": ("Salva come PDF", "Enregistrer en PDF", "Als PDF speichern"),
"Writer, editor and product lead. Long-form journalism, museum curation and the editorial and civic systems that carry them.": (
    "Autore, editor e responsabile di prodotto. Giornalismo di approfondimento, curatela museale e i sistemi editoriali e civici che li sostengono.",
    "Auteur, rédacteur et responsable produit. Journalisme de fond, curation muséale et les systèmes éditoriaux et civiques qui les portent.",
    "Autor, Redakteur und Produktverantwortlicher. Langform-Journalismus, Museumskuration und die redaktionellen und zivilen Systeme, die sie tragen."),
"Europe · remote": ("Europa · da remoto", "Europe · à distance", "Europa · remote"),
"Work Experience": ("Esperienza lavorativa", "Expérience professionnelle", "Berufserfahrung"),
"Projects": ("Progetti", "Projets", "Projekte"),
"Profile": ("Profilo", "Profil", "Profil"),
"Creative director of EPRIS Journal, curator of the EPRIS Museum and a native iOS developer. I write and edit long-form work on architecture, art and cultural memory, and I lead the product side of editorial, educational, commerce and civic systems from discovery to launch. 29 peer-reviewed papers in industrial automation and measurement.": (
    "Direttore creativo di EPRIS Journal, curatore dell’EPRIS Museum e sviluppatore iOS nativo. Scrivo e curo testi lunghi su architettura, arte e memoria culturale, e guido la parte di prodotto di sistemi editoriali, didattici, commerciali e civici dalla scoperta al lancio. 29 articoli con revisione paritaria in automazione e misurazione industriale.",
    "Directeur de la création d’EPRIS Journal, commissaire de l’EPRIS Museum et développeur iOS natif. J’écris et je relis des textes longs sur l’architecture, l’art et la mémoire culturelle, et je dirige le volet produit de systèmes éditoriaux, éducatifs, commerciaux et civiques, de la découverte au lancement. 29 articles évalués par les pairs en automatisation et mesure industrielles.",
    "Creative Director des EPRIS Journal, Kurator des EPRIS Museum und nativer iOS-Entwickler. Ich schreibe und redigiere Langtexte zu Architektur, Kunst und kulturellem Gedächtnis und verantworte die Produktseite redaktioneller, pädagogischer, kommerzieller und ziviler Systeme von der Entdeckung bis zum Launch. 29 begutachtete Beiträge zu industrieller Automatisierung und Messtechnik."),
"Experience": ("Esperienza", "Expérience", "Berufserfahrung"),
"Enterprise Systems Automation Specialist": ("Specialista di automazione dei sistemi aziendali", "Spécialiste en automatisation des systèmes d’entreprise", "Spezialist für Unternehmenssystem-Automatisierung"),
"Apr 2026 – present": ("apr 2026 – oggi", "avr. 2026 – aujourd’hui", "Apr. 2026 – heute"),
"LLC Information Technology Solutions · part-time": ("LLC Information Technology Solutions · part-time", "LLC Information Technology Solutions · temps partiel", "LLC Information Technology Solutions · Teilzeit"),
"Analyse business processes and requirements for ERP and operational automation projects.": (
    "Analisi dei processi aziendali e dei requisiti per progetti ERP e di automazione operativa.",
    "Analyse des processus métier et des besoins pour des projets ERP et d’automatisation opérationnelle.",
    "Analyse von Geschäftsprozessen und Anforderungen für ERP- und Betriebsautomatisierungsprojekte."),
"Turn them into solution structures, integration requirements and technical documentation.": (
    "Trasformazione in strutture di soluzione, requisiti di integrazione e documentazione tecnica.",
    "Traduction en structures de solution, exigences d’intégration et documentation technique.",
    "Überführung in Lösungsstrukturen, Integrationsanforderungen und technische Dokumentation."),
"Chief Technology Officer": ("Chief Technology Officer", "Directeur technique (CTO)", "Chief Technology Officer"),
"Oct 2025 – present": ("ott 2025 – oggi", "oct. 2025 – aujourd’hui", "Okt. 2025 – heute"),
"· workspace for language teachers": ("· spazio di lavoro per insegnanti di lingue", "· espace de travail pour enseignants de langues", "· Arbeitsraum für Sprachlehrkräfte"),
"Own the product and technology direction, covering lesson boards, classroom tools, generated worksheets and more than thirty classroom games.": (
    "Responsabile della direzione di prodotto e tecnologia, che comprende lavagne di lezione, strumenti per la classe, schede generate e più di trenta giochi per la classe.",
    "Responsable de la direction produit et technologie, ce qui couvre les tableaux de leçon, outils de classe, fiches générées et plus de trente jeux de classe.",
    "Verantwortung für Produkt- und Technikrichtung, darunter Lektionstafeln, Klassenzimmer-Werkzeuge, erzeugte Arbeitsblätter und mehr als dreißig Klassenspiele."),
"Creative Director": ("Direttore creativo", "Directeur de la création", "Creative Director"),
"Jul 2025 – present": ("lug 2025 – oggi", "juil. 2025 – aujourd’hui", "Juli 2025 – heute"),
"· independent journal of art, architecture and design, Milan and Kyiv": (
    "· rivista indipendente di arte, architettura e design, Milano e Kyiv",
    "· revue indépendante d’art, d’architecture et de design, Milan et Kyiv",
    "· unabhängige Zeitschrift für Kunst, Architektur und Design, Mailand und Kyjiw"),
"Wrote stories and reviews for the journal.": (
    "Autore di articoli e recensioni per la rivista.",
    "Auteur d’articles et de critiques pour la revue.",
    "Autor von Beiträgen und Rezensionen der Zeitschrift."),
"Stories on contemporary art, architecture and design cover Cape Town’s Zeitz MOCAA, Seville, Copenhagen’s museums, the Bauhaus years, Antony Gormley, Tomás Saraceno, Pierre Huyghe and Mona Hatoum; the reviews cover restaurants and interiors where design is the experience.": (
    "Testi su arte contemporanea, architettura e design, tra cui lo Zeitz MOCAA di Città del Capo, Siviglia, i musei di Copenaghen, gli anni del Bauhaus, Antony Gormley, Tomás Saraceno, Pierre Huyghe e Mona Hatoum; le recensioni riguardano ristoranti e interni in cui il design è l’esperienza.",
    "Textes sur l’art contemporain, l’architecture et le design, dont le Zeitz MOCAA du Cap, Séville, les musées de Copenhague, les années du Bauhaus, Antony Gormley, Tomás Saraceno, Pierre Huyghe et Mona Hatoum ; les critiques portent sur des restaurants et des intérieurs où le design est l’expérience.",
    "Texte zu zeitgenössischer Kunst, Architektur und Design, darunter das Zeitz MOCAA in Kapstadt, Sevilla, Kopenhagens Museen, die Bauhaus-Jahre, Antony Gormley, Tomás Saraceno, Pierre Huyghe und Mona Hatoum; die Rezensionen behandeln Restaurants und Interieurs, in denen das Design das Erlebnis ist."),
"Long-form interviews with artists, architects, photographers and institutions, among them Museo Nivola, Federica Gioffredi, Nicolas Delarre and Stephen Spartana.": (
    "Interviste approfondite con artisti, architetti, fotografi e istituzioni, tra cui il Museo Nivola, Federica Gioffredi, Nicolas Delarre e Stephen Spartana.",
    "Longs entretiens avec des artistes, des architectes, des photographes et des institutions, dont le Museo Nivola, Federica Gioffredi, Nicolas Delarre et Stephen Spartana.",
    "Ausführliche Interviews mit Künstlern, Architekten, Fotografen und Institutionen, darunter das Museo Nivola, Federica Gioffredi, Nicolas Delarre und Stephen Spartana."),
"Run interviews end to end, from research and questionnaires in English and French to editing and approval by the interviewee.": (
    "Gestione completa delle interviste, dalla ricerca ai questionari in inglese e francese fino alla redazione e all’approvazione da parte dell’intervistato.",
    "Conduite complète des entretiens, de la recherche et des questionnaires en anglais et en français jusqu’à l’édition et à la validation par la personne interrogée.",
    "Interviews von Anfang bis Ende, von der Recherche über Fragebögen auf Englisch und Französisch bis zu Redaktion und Freigabe durch die interviewte Person."),
"Co-edited the Autumn 2026 edition,": ("Co-editor dell’edizione Autunno 2026,", "Co-rédaction du numéro Automne 2026,", "Mitherausgabe der Ausgabe Herbst 2026,"),
": 52 pieces in six sections, a 230 × 300 mm print layout and an online reader.": (
    ": 52 contributi in sei sezioni, un’impaginazione di stampa di 230 × 300 mm e un lettore online.",
    " : 52 contributions en six sections, une mise en page imprimée de 230 × 300 mm et un lecteur en ligne.",
    ": 52 Beiträge in sechs Rubriken, ein Drucklayout von 230 × 300 mm und ein Online-Reader."),
"The architecture combines a Node.js and Express API on PostgreSQL, WebSockets for live boards, Stripe billing and a native iOS app, backed by about 90 backend test files.": (
    "L’architettura unisce API Node.js ed Express su PostgreSQL, WebSocket per le lavagne in tempo reale, pagamenti con Stripe e un’app iOS nativa, con circa 90 file di test del backend.",
    "L’architecture associe une API Node.js et Express sur PostgreSQL, des WebSockets pour les tableaux en direct, la facturation Stripe et une application iOS native, avec environ 90 fichiers de tests côté serveur.",
    "Die Architektur verbindet eine Node.js- und Express-API auf PostgreSQL, WebSockets für Live-Tafeln, Stripe-Abrechnung und eine native iOS-App, abgesichert durch rund 90 Backend-Testdateien."),
"Brought AI-assisted features into production behind content-safety and personal-data tests.": (
    "Messa in produzione di funzioni assistite dall’IA con test su sicurezza dei contenuti e dati personali.",
    "Mise en production de fonctionnalités assistées par l’IA, protégées par des tests de sécurité des contenus et de données personnelles.",
    "KI-gestützte Funktionen in den Produktivbetrieb gebracht, abgesichert durch Tests zu Inhaltssicherheit und personenbezogenen Daten."),
"Reworked the phone experience of the board in the iOS app (touch handling, pan and zoom, card opening) and improved the deployment workflow.": (
    "Rielaborazione dell’esperienza della lavagna su telefono nell’app iOS (gestione del tocco, scorrimento e zoom, apertura delle schede) e miglioramento del flusso di distribuzione.",
    "Refonte de l’expérience du tableau sur téléphone dans l’application iOS (gestion du toucher, défilement et zoom, ouverture des fiches) et amélioration du flux de déploiement.",
    "Überarbeitung der Tafelbedienung auf dem Telefon in der iOS-App (Touch-Steuerung, Verschieben und Zoomen, Öffnen von Karten) und Verbesserung des Bereitstellungsablaufs."),
"Conceived and curate the EPRIS Museum, which holds 686 openly licensed works by 384 artists in 48 halls, each credited with its licence and collection.": (
    "Ideatore e curatore dell’EPRIS Museum, which holds 686 opere con licenza aperta di 384 artisti in 48 sale, ciascuna con licenza e collezione indicate.",
    "Concepteur et commissaire de l’EPRIS Museum, which holds 686 œuvres sous licence libre de 384 artistes dans 48 salles, chacune créditée avec sa licence et sa collection.",
    "Konzeption und Kuration des EPRIS Museum, which holds 686 offen lizenzierte Werke von 384 Künstlerinnen und Künstlern in 48 Sälen, jedes mit Lizenz und Sammlung ausgewiesen."),
"Built and run its platform, with halls, works and artists kept as structured data and generated into a static site, with a private admin for exhibitions and publishing, on a Linux VPS under systemd; every publish pings IndexNow.": (
    "Sviluppo e gestione della piattaforma, con sale, opere e artisti come dati strutturati, generati in un sito statico, con un’area di amministrazione privata per mostre e pubblicazione, su un VPS Linux sotto systemd; a ogni pubblicazione parte un ping a IndexNow.",
    "Développement et exploitation de la plateforme, avec les salles, œuvres et artistes tenus comme données structurées et générés en site statique, avec une administration privée pour les expositions et la publication, sur un VPS Linux sous systemd ; chaque publication notifie IndexNow.",
    "Aufbau und Betrieb der Plattform, auf der Säle, Werke und Künstler als strukturierte Daten vorliegen und daraus eine statische Website entsteht, mit privatem Admin für Ausstellungen und Veröffentlichung, auf einem Linux-VPS unter systemd; jede Veröffentlichung meldet sich bei IndexNow."),
"Designed its REST API with scoped tokens (read, write, publish, payments), rate limits and an audit log. One idempotent request creates a whole exhibition (hall, images, wall dimensions, captions) and a repeat request updates it instead of duplicating it.": (
    "Progettazione dell’API REST, che prevede token con permessi (lettura, scrittura, pubblicazione, pagamenti), limiti di richieste e registro di audit. Una sola richiesta idempotente crea un’intera mostra (sala, immagini, dimensioni a parete, didascalie) e una richiesta ripetuta la aggiorna senza duplicarla.",
    "Conception de l’API REST avec des jetons à droits limités (lecture, écriture, publication, paiements), limites de débit et journal d’audit. Une seule requête idempotente crée une exposition entière (salle, images, dimensions au mur, cartels) et une requête répétée la met à jour sans doublon.",
    "Entwurf der REST-API samt Token mit Berechtigungen (Lesen, Schreiben, Veröffentlichen, Zahlungen), Ratenbegrenzung und Audit-Log. Eine idempotente Anfrage legt eine ganze Ausstellung an (Saal, Bilder, Wandmaße, Bildtexte), eine wiederholte Anfrage aktualisiert sie, statt sie zu duplizieren."),
"Source works through the open-access APIs and IIIF image services of the Rijksmuseum, the Met and the Cleveland Museum of Art. Each work stores its own licence, credit line and source link, checked against the collection record before publication.": (
    "Reperimento delle opere tramite le API open access e i servizi di immagini IIIF di Rijksmuseum, Met e Cleveland Museum of Art. Ogni opera conserva licenza, crediti e link alla fonte, verificati sulla scheda della collezione prima della pubblicazione.",
    "Sélection des œuvres via les API en accès libre et les services d’images IIIF du Rijksmuseum, du Met et du Cleveland Museum of Art. Chaque œuvre conserve sa licence, sa mention de crédit et son lien source, vérifiés sur la notice de la collection avant publication.",
    "Recherche der Werke über die Open-Access-APIs und IIIF-Bilddienste von Rijksmuseum, Met und Cleveland Museum of Art. Jedes Werk speichert Lizenz, Credit-Zeile und Quellenlink, vor der Veröffentlichung am Sammlungseintrag geprüft."),
"The image pipeline generates WebP variants and wall thumbnails on upload, with size limits and low-resolution warnings.": (
    "La pipeline delle immagini genera al caricamento varianti WebP e miniature per le pareti, con limiti di dimensione e avvisi di bassa risoluzione.",
    "La chaîne d’images génère au téléversement des variantes WebP et des vignettes murales, avec limites de taille et alertes de faible résolution.",
    "Die Bildpipeline erzeugt beim Hochladen WebP-Varianten und Wandminiaturen, mit Größenlimits und Warnungen bei niedriger Auflösung."),
"A free online museum of 686 public-domain and openly licensed works: static site, token-scoped publishing API, open-access collection imports and an open call for living artists.": (
    "Un museo online gratuito di 686 opere di pubblico dominio e con licenza aperta: sito statico, API di pubblicazione con token, importazione da collezioni open access e un invito aperto agli artisti viventi.",
    "Un musée en ligne gratuit de 686 œuvres du domaine public et sous licence libre : site statique, API de publication à jetons, imports de collections en accès libre et appel ouvert aux artistes vivants.",
    "Ein kostenloses Online-Museum mit 686 gemeinfreien und offen lizenzierten Werken: statische Website, tokenbasierte Veröffentlichungs-API, Importe aus Open-Access-Sammlungen und offener Aufruf an lebende Künstlerinnen und Künstler."),
"Teacher workspace: editable lessons, worksheets, YouTube as class material and classroom games. Node.js, PostgreSQL, WebSockets, Stripe, native iOS app.": (
    "Spazio di lavoro per insegnanti: lezioni modificabili, schede di lavoro, YouTube come materiale didattico e giochi per la classe. Node.js, PostgreSQL, WebSocket, Stripe, app iOS nativa.",
    "Espace de travail pour enseignants : leçons modifiables, fiches d’exercices, YouTube comme support de cours et jeux de classe. Node.js, PostgreSQL, WebSockets, Stripe, application iOS native.",
    "Arbeitsraum für Lehrkräfte: bearbeitbare Lektionen, Arbeitsblätter, YouTube als Unterrichtsmaterial und Klassenspiele. Node.js, PostgreSQL, WebSockets, Stripe, native iOS-App."),
"Swift and SwiftUI, TypeScript, Node.js and Express, Python, SQL (PostgreSQL, SQLite, Oracle), React and Next.js, REST API design (scoped tokens, idempotent writes, rate limiting), WebSockets, Stripe, IIIF and museum open-access APIs, LLM integrations, Linux and systemd, Docker, CI/CD, automated testing.": (
    "Swift e SwiftUI, TypeScript, Node.js ed Express, Python, SQL (PostgreSQL, SQLite, Oracle), React e Next.js, progettazione di API REST (token con permessi, scritture idempotenti, limiti di richieste), WebSocket, Stripe, IIIF e API open access dei musei, integrazioni LLM, Linux e systemd, Docker, CI/CD, test automatici.",
    "Swift et SwiftUI, TypeScript, Node.js et Express, Python, SQL (PostgreSQL, SQLite, Oracle), React et Next.js, conception d’API REST (jetons à droits limités, écritures idempotentes, limitation de débit), WebSockets, Stripe, IIIF et API en accès libre des musées, intégrations LLM, Linux et systemd, Docker, CI/CD, tests automatisés.",
    "Swift und SwiftUI, TypeScript, Node.js und Express, Python, SQL (PostgreSQL, SQLite, Oracle), React und Next.js, REST-API-Design (Token mit Berechtigungen, idempotente Schreibzugriffe, Ratenbegrenzung), WebSockets, Stripe, IIIF und Open-Access-APIs der Museen, LLM-Integrationen, Linux und systemd, Docker, CI/CD, automatisierte Tests."),
"Built the editorial system around a publishing flow, translation into seven languages, picture research and rights clearance.": (
    "Realizzazione del sistema editoriale, con flusso di pubblicazione, traduzione in sette lingue, ricerca iconografica e gestione dei diritti.",
    "Construction du système éditorial, avec flux de publication, traduction en sept langues, recherche iconographique et clarification des droits.",
    "Aufbau des Redaktionssystems mit Veröffentlichungsablauf, Übersetzung in sieben Sprachen, Bildrecherche und Rechteklärung."),
"Founder and Product Lead": ("Fondatore e responsabile di prodotto", "Fondateur et responsable produit", "Gründer und Produktverantwortlicher"),
"2024 – present": ("2024 – oggi", "2024 – aujourd’hui", "2024 – heute"),
"· independent digital product studio": ("· studio indipendente di prodotti digitali", "· studio indépendant de produits numériques", "· unabhängiges Studio für digitale Produkte"),
"Lead discovery, product strategy, information architecture, UX and delivery for client and in-house products.": (
    "Guida di discovery, strategia di prodotto, architettura dell’informazione, UX e rilascio per prodotti di clienti e interni.",
    "Pilotage de la découverte, de la stratégie produit, de l’architecture de l’information, de l’UX et de la livraison pour des produits clients et internes.",
    "Leitung von Discovery, Produktstrategie, Informationsarchitektur, UX und Auslieferung für Kunden- und Eigenprodukte."),
"Shipped and operate products in publishing, education, retail, ERP and civic services, including native iOS apps.": (
    "Rilascio e gestione di prodotti in editoria, formazione, retail, ERP e servizi civici, comprese app iOS native.",
    "Livraison et exploitation de produits dans l’édition, l’éducation, le commerce, l’ERP et les services civiques, dont des applications iOS natives.",
    "Auslieferung und Betrieb von Produkten in Verlagswesen, Bildung, Einzelhandel, ERP und zivilen Diensten, darunter native iOS-Apps."),
"Heritage and Digital Art Practice": ("Pratica di patrimonio e arte digitale", "Pratique du patrimoine et de l’art numérique", "Praxis für Kulturerbe und digitale Kunst"),
"Independent research, writing and interactive works": ("Ricerca indipendente, scrittura e opere interattive", "Recherche indépendante, écriture et œuvres interactives", "Unabhängige Forschung, Schreiben und interaktive Arbeiten"),
"Visual atlases and documentary platforms where an archive becomes a route.": (
    "Atlanti visivi e piattaforme documentarie in cui un archivio diventa un percorso.",
    "Atlas visuels et plateformes documentaires où une archive devient un parcours .",
    "Visuelle Atlanten und Dokumentationsplattformen, in denen ein Archiv zu einem Weg wird."),
"Selected work": ("Lavori selezionati", "Réalisations choisies", "Ausgewählte Arbeiten"),
"Irpin City": ("Irpin City", "Irpin City", "Irpin City"),
"iOS · 2026": ("iOS · 2026", "iOS · 2026", "iOS · 2026"),
"Independent city guide: transport, 3D map with shelters, alerts, power schedule, utilities, 50 routes with navigation.": (
    "Guida indipendente della città: trasporti, mappa 3D con rifugi, allerte, orari dell’elettricità, servizi, 50 percorsi con navigazione.",
    "Guide indépendant de la ville : transports, carte 3D avec abris, alertes, horaires d’électricité, services, 50 itinéraires avec navigation.",
    "Unabhängiger Stadtführer: Verkehr, 3D-Karte mit Schutzräumen, Warnungen, Stromplan, Versorgung, 50 Routen mit Navigation."),
"EPRIS Journal app": ("App EPRIS Journal", "Application EPRIS Journal", "EPRIS-Journal-App"),
"iOS": ("iOS", "iOS", "iOS"),
"The journal on iPhone and iPad: native typesetting, full-screen photography, offline reading. On the App Store.": (
    "La rivista su iPhone e iPad: impaginazione nativa, fotografia a tutto schermo, lettura offline. Sull’App Store.",
    "La revue sur iPhone et iPad : composition native, photographie plein écran, lecture hors ligne. Sur l’App Store.",
    "Die Zeitschrift auf iPhone und iPad: native Typografie, vollflächige Fotografie, Offline-Lesen. Im App Store."),
"EPRIS Museum": ("EPRIS Museum", "EPRIS Museum", "EPRIS Museum"),
"web": ("web", "web", "Web"),
"47 measured drawings of Italian buildings and seven courses, in English, Italian and Russian.": (
    "47 disegni misurati di edifici italiani e sette corsi, in inglese, italiano e russo.",
    "47 relevés dessinés de bâtiments italiens et sept cours, en anglais, italien et russe.",
    "47 vermessene Zeichnungen italienischer Bauten und sieben Kurse, auf Englisch, Italienisch und Russisch."),
"web · open source": ("web · open source", "web · open source", "Web · Open Source"),
"Relational modeller for Oracle with DDL import and export and an SQL sandbox, no build step.": (
    "Modellatore relazionale per Oracle con import ed export DDL e una sandbox SQL, senza fase di build.",
    "Modeleur relationnel pour Oracle avec import et export DDL et un bac à sable SQL, sans étape de build.",
    "Relationaler Modellierer für Oracle mit DDL-Import und -Export und einer SQL-Sandbox, ohne Build-Schritt."),
"Catalogue, stock import and record linkage for a clothing retailer, correct under concurrent writers.": (
    "Catalogo, importazione delle giacenze e collegamento dei record per un rivenditore di abbigliamento, corretti anche con scritture concorrenti.",
    "Catalogue, import des stocks et liaison d’enregistrements pour un détaillant de vêtements, justes même sous écritures concurrentes.",
    "Katalog, Bestandsimport und Datensatzverknüpfung für einen Bekleidungshändler, korrekt auch bei gleichzeitigen Schreibzugriffen."),
"29 peer-reviewed papers, 2021–2026, mostly in Scopus-indexed proceedings; cited 70+ times, including in": (
    "29 articoli con revisione paritaria, 2021–2026, per lo più in atti indicizzati in Scopus; citati più di 70 volte, anche in",
    "29 articles évalués par les pairs, 2021–2026, surtout dans des actes indexés par Scopus ; cités plus de 70 fois, notamment dans",
    "29 begutachtete Beiträge, 2021–2026, überwiegend in Scopus-indizierten Tagungsbänden; über 70-mal zitiert, unter anderem in"),
". Full list:": (". Elenco completo:", ". Liste complète :", ". Vollständige Liste:"),
"Intellectual property": ("Proprietà intellettuale", "Propriété intellectuelle", "Geistiges Eigentum"),
"Certificate of copyright registration No. 142485 for the software “Software complex for intelligent assessment of financial risks based on fuzzy logic and Boolean minimisation” (“Fuzzy risk assessment system”)": (
    "Certificato di registrazione del diritto d’autore n. 142485 per il software «Complesso software per la valutazione intelligente dei rischi finanziari basato sulla logica fuzzy e sulla minimizzazione booleana» («Sistema di valutazione del rischio fuzzy»)",
    "Certificat d’enregistrement du droit d’auteur n° 142485 pour le logiciel « Ensemble logiciel d’évaluation intelligente des risques financiers fondé sur la logique floue et la minimisation booléenne » (« Système d’évaluation floue des risques »)",
    "Urheberrechtsregistrierung Nr. 142485 für die Software „Softwarekomplex zur intelligenten Bewertung finanzieller Risiken auf Grundlage von Fuzzy-Logik und Boolescher Minimierung“ („System zur Fuzzy-Risikobewertung“)"),
"Ukrainian National Office of Intellectual Property and Innovation · registered 12 February 2026 · author and sole owner of the economic rights": (
    "Ufficio nazionale ucraino per la proprietà intellettuale e l’innovazione · registrato il 12 febbraio 2026 · autore e unico titolare dei diritti patrimoniali",
    "Office national ukrainien de la propriété intellectuelle et de l’innovation · enregistré le 12 février 2026 · auteur et unique titulaire des droits patrimoniaux",
    "Ukrainisches Nationales Amt für geistiges Eigentum und Innovation · registriert am 12. Februar 2026 · Autor und alleiniger Inhaber der wirtschaftlichen Rechte"),
"Certifications": ("Certificazioni", "Certifications", "Zertifikate"),
"Linux Essentials (verified badge)": ("Linux Essentials (badge verificato)", "Linux Essentials (badge vérifié)", "Linux Essentials (verifiziertes Abzeichen)"),
"Verified badge for the NDG Linux Essentials course: command line, files and permissions, processes, users and system administration basics.": (
    "Badge verificato del corso NDG Linux Essentials: riga di comando, file e permessi, processi, utenti e basi di amministrazione del sistema.",
    "Badge vérifié du cours NDG Linux Essentials : ligne de commande, fichiers et droits, processus, utilisateurs et bases de l’administration système.",
    "Verifiziertes Abzeichen des Kurses NDG Linux Essentials: Kommandozeile, Dateien und Rechte, Prozesse, Benutzer und Grundlagen der Systemadministration."),
"Verify on netacad.com": ("Verifica su netacad.com", "Vérifier sur netacad.com", "Auf netacad.com prüfen"),
"Introduction to Linux (certificate)": ("Introduction to Linux (certificato)", "Introduction to Linux (certificat)", "Introduction to Linux (Zertifikat)"),
"Prometheus · The Linux Foundation": ("Prometheus · The Linux Foundation",)*3,
"Introduction to Linux": ("Introduction to Linux",)*3,
"Certificate for the Linux Foundation course Introduction to Linux: system concepts, command line, file operations, processes, text processing, networking, bash scripting and local security.": (
    "Certificato del corso Introduction to Linux della Linux Foundation: concetti di sistema, riga di comando, operazioni sui file, processi, elaborazione del testo, rete, scripting bash e sicurezza locale.",
    "Certificat du cours Introduction to Linux de la Linux Foundation : concepts du système, ligne de commande, opérations sur les fichiers, processus, traitement de texte, réseau, scripts bash et sécurité locale.",
    "Zertifikat für den Kurs Introduction to Linux der Linux Foundation: Systemkonzepte, Kommandozeile, Dateioperationen, Prozesse, Textverarbeitung, Netzwerk, Bash-Skripte und lokale Sicherheit."),
"Verify on certs.prometheus.org.ua": ("Verifica su certs.prometheus.org.ua", "Vérifier sur certs.prometheus.org.ua", "Auf certs.prometheus.org.ua prüfen"),
"Prometheus certificate: Introduction to Linux, The Linux Foundation": ("Certificato Prometheus: Introduction to Linux, The Linux Foundation", "Certificat Prometheus : Introduction to Linux, The Linux Foundation", "Prometheus-Zertifikat: Introduction to Linux, The Linux Foundation"),
"Cisco Networking Academy Linux Essentials verified badge": ("Badge verificato Linux Essentials di Cisco Networking Academy", "Badge vérifié Linux Essentials de Cisco Networking Academy", "Verifiziertes Linux-Essentials-Abzeichen der Cisco Networking Academy"),
"Skills": ("Competenze", "Compétences", "Fähigkeiten"),
"Long-form writing and interviewing, structural and line editing, fact-checking, issue planning, print production, picture research, Creative Commons and rights clearance.": (
    "Scrittura e interviste di approfondimento, editing strutturale e di riga, fact-checking, pianificazione dei numeri, produzione di stampa, ricerca iconografica, Creative Commons e gestione dei diritti.",
    "Écriture et entretiens de fond, édition structurelle et de ligne, vérification des faits, planification des numéros, production imprimée, recherche iconographique, Creative Commons et clarification des droits.",
    "Langform-Schreiben und -Interviews, struktureller und Zeilenlektorat, Faktenprüfung, Ausgabenplanung, Printproduktion, Bildrecherche, Creative Commons und Rechteklärung."),
"Product": ("Prodotto", "Produit", "Produkt"),
"Discovery, strategy, information architecture, service design, UX direction, roadmaps, requirements, QA and launch.": (
    "Discovery, strategia, architettura dell’informazione, service design, direzione UX, roadmap, requisiti, QA e lancio.",
    "Découverte, stratégie, architecture de l’information, design de services, direction UX, feuilles de route, besoins, assurance qualité et lancement.",
    "Discovery, Strategie, Informationsarchitektur, Service Design, UX-Leitung, Roadmaps, Anforderungen, QA und Launch."),
"Technical": ("Tecniche", "Techniques", "Technik"),
'Independent guide to the town of Irpin, written in Swift and SwiftUI. A 3D map built on OpenStreetMap data with MapLibre Native, buildings extruded by floor count, shelter clusters and tiles cached for offline use; train and minibus timetables with stop-by-stop estimates; air-raid alerts by push notification and the power-outage schedule; widgets and Live Activities fed from an App Group snapshot; booking with the service centre through its electronic queue; an on-device wallet for utilities, documents and meter readings, locked with Face ID and backed up to an encrypted file. No accounts, advertising or analytics; signed data sets update tariffs without a new release.': (
    'Guida indipendente alla città di Irpin, scritta in Swift e SwiftUI. Mappa 3D su dati OpenStreetMap con MapLibre Native, edifici estrusi per numero di piani, gruppi di rifugi e tile in cache per l’uso offline; orari di treni e minibus con stime fermata per fermata; allerte aeree tramite notifiche push e calendario delle interruzioni di corrente; widget e Live Activities alimentati da un’istantanea in un App Group; prenotazione presso lo sportello dei servizi tramite la coda elettronica; un portafoglio sul dispositivo per utenze, documenti e letture dei contatori, protetto da Face ID e salvato in un backup cifrato. Nessun account, pubblicità o analisi; set di dati firmati aggiornano le tariffe senza una nuova versione.',
    'Guide indépendant de la ville d’Irpin, écrit en Swift et SwiftUI. Carte 3D sur données OpenStreetMap avec MapLibre Native, bâtiments extrudés selon le nombre d’étages, regroupements d’abris et tuiles mises en cache pour un usage hors ligne ; horaires des trains et des minibus avec estimation arrêt par arrêt ; alertes aériennes par notification push et calendrier des coupures d’électricité ; widgets et Live Activities alimentés par un instantané dans un App Group ; rendez-vous au centre de services via sa file d’attente électronique ; un portefeuille sur l’appareil pour les charges, les documents et les relevés de compteurs, verrouillé par Face ID et sauvegardé dans un fichier chiffré. Sans compte, publicité ni analyse ; des jeux de données signés mettent à jour les tarifs sans nouvelle version.',
    'Unabhängiger Stadtführer für Irpin, geschrieben in Swift und SwiftUI. 3D-Karte auf OpenStreetMap-Daten mit MapLibre Native, Gebäude nach Geschosszahl extrudiert, Schutzraum-Cluster und Kacheln im Cache für die Offline-Nutzung; Fahrpläne für Züge und Kleinbusse mit Zeitschätzung für jede Haltestelle; Luftalarm per Push-Benachrichtigung und der Plan der Stromabschaltungen; Widgets und Live Activities, gespeist aus einem Snapshot in einer App Group; Terminbuchung im Bürgerservice über dessen elektronische Warteschlange; eine Brieftasche auf dem Gerät für Nebenkosten, Dokumente und Zählerstände, mit Face ID gesperrt und in einer verschlüsselten Datei gesichert. Keine Konten, keine Werbung, keine Analyse; signierte Datensätze aktualisieren Tarife ohne neues Release.'),
'Native reader for iPhone and iPad in Swift and SwiftUI with typeset articles, full-screen photography and offline reading; push notifications through APNs with deep links into articles; an editors’ area with Sign in with Apple, a block editor, photo upload, drafts and scheduled publishing against the journal’s API. Built to Apple’s privacy requirements, with a privacy manifest and in-app account deletion that revokes the Apple tokens. On the App Store.': (
    'Lettore nativo per iPhone e iPad in Swift e SwiftUI, con articoli composti tipograficamente, fotografia a schermo intero e lettura offline; notifiche push tramite APNs con deep link agli articoli; un’area per la redazione con Sign in with Apple, editor a blocchi, caricamento delle foto, bozze e pubblicazione programmata tramite l’API della rivista. Conforme ai requisiti di privacy di Apple, con manifesto della privacy ed eliminazione dell’account dall’app che revoca i token Apple. Disponibile sull’App Store.',
    'Lecteur natif pour iPhone et iPad en Swift et SwiftUI, avec articles composés typographiquement, photographie plein écran et lecture hors ligne ; notifications push via APNs avec liens profonds vers les articles ; un espace rédaction avec Sign in with Apple, éditeur par blocs, envoi de photos, brouillons et publication programmée via l’API du journal. Conforme aux exigences de confidentialité d’Apple, avec manifeste de confidentialité et suppression du compte dans l’app qui révoque les jetons Apple. Sur l’App Store.',
    'Native Lese-App für iPhone und iPad in Swift und SwiftUI mit typografisch gesetzten Artikeln, Vollbildfotografie und Offline-Lesen; Push-Benachrichtigungen über APNs mit Deep Links in die Artikel; ein Redaktionsbereich mit Sign in with Apple, Block-Editor, Foto-Upload, Entwürfen und geplanter Veröffentlichung über die API des Magazins. Gebaut nach Apples Datenschutzvorgaben, mit Privacy Manifest und Kontolöschung in der App, die die Apple-Tokens widerruft. Im App Store.'),
'A free online museum of public-domain and Creative Commons works. Halls, works and artists are kept as structured data and built into a static site; a REST publishing API with scoped tokens, rate limiting, an audit log and idempotent writes; imports from open-access collection APIs and IIIF services, with licence, credit line and source checked against the catalogue record; a WebP image pipeline; IndexNow notifications on every publication; an open call for living artists.': (
    'Un museo online gratuito di opere di pubblico dominio e con licenze Creative Commons. Sale, opere e artisti sono conservati come dati strutturati e trasformati in un sito statico; un’API REST di pubblicazione con token a permessi, limiti di frequenza, registro di audit e scritture idempotenti; importazioni dalle API di accesso aperto e dai servizi IIIF delle collezioni, con licenza, crediti e fonte verificati sulla scheda di catalogo; una pipeline di immagini WebP; notifiche IndexNow a ogni pubblicazione; un bando aperto per artisti viventi.',
    'Un musée en ligne gratuit d’œuvres du domaine public et sous licences Creative Commons. Salles, œuvres et artistes sont conservés sous forme de données structurées et assemblés en site statique ; une API REST de publication avec jetons à droits limités, limitation de débit, journal d’audit et écritures idempotentes ; imports depuis les API en accès ouvert et les services IIIF des collections, avec licence, mention et source vérifiées sur la notice du catalogue ; une chaîne de traitement d’images WebP ; des notifications IndexNow à chaque publication ; un appel ouvert aux artistes vivants.',
    'Ein kostenloses Online-Museum gemeinfreier und Creative-Commons-lizenzierter Werke. Säle, Werke und Künstler werden als strukturierte Daten geführt und zu einer statischen Website gebaut; eine REST-API zur Veröffentlichung mit berechtigungsbeschränkten Tokens, Ratenbegrenzung, Audit-Log und idempotenten Schreibvorgängen; Importe aus Open-Access-APIs und IIIF-Diensten der Sammlungen, mit Lizenz, Bildnachweis und Quelle gegen den Katalogeintrag geprüft; eine WebP-Bildpipeline; IndexNow-Benachrichtigungen bei jeder Veröffentlichung; ein offener Aufruf an lebende Künstler.'),
'An iOS atlas of measured drawings of Italian architecture with structured courses in English, Italian and Russian, built in SwiftUI. It works entirely offline, since content and images are bundled with the app, with no account, no analytics and no network requests.': (
    'Un atlante iOS di rilievi dell’architettura italiana con corsi strutturati in inglese, italiano e russo, realizzato in SwiftUI. Funziona interamente offline, perché contenuti e immagini sono inclusi nell’app, senza account, senza analisi e senza richieste di rete.',
    'Un atlas iOS de relevés de l’architecture italienne avec des cours structurés en anglais, en italien et en russe, réalisé en SwiftUI. Il fonctionne entièrement hors ligne, car contenus et images sont intégrés à l’app, sans compte, sans analyse et sans requête réseau.',
    'Ein iOS-Atlas von Bauaufnahmen italienischer Architektur mit strukturierten Kursen auf Englisch, Italienisch und Russisch, gebaut in SwiftUI. Er funktioniert vollständig offline, denn Inhalte und Bilder sind in der App enthalten, ohne Konto, ohne Analyse und ohne Netzwerkanfragen.'),
'A workspace for language teachers with lesson boards edited live over WebSockets, generated worksheets and classroom games, video as lesson material, and LLM-assisted features under automated content-safety and personal-data tests. REST API on Node.js and Express over PostgreSQL, Stripe billing, a native iOS client, automated backend tests and CI/CD.': (
    'Uno spazio di lavoro per insegnanti di lingue con lavagne di lezione modificate in tempo reale via WebSocket, schede ed esercizi generati, giochi per la classe, video come materiale didattico e funzioni basate su LLM sotto test automatici di sicurezza dei contenuti e dei dati personali. API REST su Node.js ed Express con PostgreSQL, pagamenti con Stripe, un client iOS nativo, test automatici del backend e CI/CD.',
    'Un espace de travail pour les enseignants de langues avec tableaux de cours modifiés en temps réel via WebSocket, fiches générées et jeux pour la classe, vidéo comme support de cours et fonctions assistées par LLM sous tests automatisés de sécurité des contenus et des données personnelles. API REST en Node.js et Express sur PostgreSQL, facturation Stripe, un client iOS natif, tests automatisés du backend et CI/CD.',
    'Ein Arbeitsbereich für Sprachlehrkräfte, darin Unterrichtstafeln, die in Echtzeit über WebSockets bearbeitet werden, generierte Arbeitsblätter und Unterrichtsspiele, Video als Unterrichtsmaterial und LLM-gestützte Funktionen unter automatisierten Tests für Inhaltssicherheit und personenbezogene Daten. REST-API auf Node.js und Express mit PostgreSQL, Abrechnung über Stripe, ein nativer iOS-Client, automatisierte Backend-Tests und CI/CD.'),
'An open-source relational modeller for Oracle that runs in the browser with no build step, with a visual editor for tables, keys and relationships, DDL import and export, and an SQL sandbox for testing the schema.': (
    'Un modellatore relazionale open source per Oracle che funziona nel browser senza fase di build, con editor visivo di tabelle, chiavi e relazioni, importazione ed esportazione DDL e una sandbox SQL per provare lo schema.',
    'Un outil de modélisation relationnelle open source pour Oracle qui fonctionne dans le navigateur sans étape de build, avec éditeur visuel de tables, de clés et de relations, import et export DDL et un bac à sable SQL pour tester le schéma.',
    'Ein quelloffener relationaler Modellierer für Oracle, der ohne Build-Schritt im Browser läuft und einen visuellen Editor für Tabellen, Schlüssel und Beziehungen, DDL-Import und -Export sowie eine SQL-Sandbox zum Testen des Schemas bietet.'),
"Embedded and industrial": ("Sistemi embedded e industriali", "Systèmes embarqués et industriels", "Eingebettete und industrielle Systeme"),
"Embedded and real-time data acquisition systems, hardware for information collection, IoT and edge computing, industrial automation and control-system synthesis for Industry 4.0, information and measurement systems and the metrology of automated control systems, fuzzy-logic and neuro-fuzzy control, machine learning for process optimisation and environmental monitoring, computer vision for object localisation and identification.": (
    "Sistemi embedded e di acquisizione dati in tempo reale, hardware per la raccolta delle informazioni, IoT ed edge computing, automazione industriale e sintesi di sistemi di controllo per l’Industria 4.0, sistemi informativi e di misura e metrologia dei sistemi di controllo automatizzati, controllo a logica fuzzy e neuro-fuzzy, machine learning per l’ottimizzazione dei processi e il monitoraggio ambientale, visione artificiale per la localizzazione e l’identificazione di oggetti.",
    "Systèmes embarqués et d’acquisition de données en temps réel, matériel de collecte d’informations, IoT et edge computing, automatisation industrielle et synthèse de systèmes de commande pour l’Industrie 4.0, systèmes d’information et de mesure et métrologie des systèmes de commande automatisés, commande à logique floue et neuro-floue, apprentissage automatique pour l’optimisation des procédés et la surveillance environnementale, vision par ordinateur pour la localisation et l’identification d’objets.",
    "Eingebettete Systeme und Echtzeit-Datenerfassung, Hardware zur Informationserfassung, IoT und Edge Computing, industrielle Automatisierung und Synthese von Regelungssystemen für Industrie 4.0, Informations- und Messsysteme sowie Metrologie automatisierter Steuerungssysteme, Fuzzy- und Neuro-Fuzzy-Regelung, maschinelles Lernen zur Prozessoptimierung und Umweltüberwachung, Computer Vision zur Lokalisierung und Identifizierung von Objekten."),
"Languages": ("Lingue", "Langues", "Sprachen"),
"Ukrainian (native), English (B1), German (B1), Polish (A2), Italian (A1).": (
    "Ucraino (madrelingua), inglese (B1), tedesco (B1), polacco (A2), italiano (A1).",
    "Ukrainien (langue maternelle), anglais (B1), allemand (B1), polonais (A2), italien (A1).",
    "Ukrainisch (Muttersprache), Englisch (B1), Deutsch (B1), Polnisch (A2), Italienisch (A1)."),
"Updated November 2026 · munister.com/cv.html": (
    "Aggiornato a novembre 2026 · munister.com/cv.html",
    "Mis à jour en novembre 2026 · munister.com/cv.html",
    "Stand November 2026 · munister.com/cv.html"),
# ---- home: heritage block and project picture alt texts -------------------
'EPRIS Museum: the opening screen, a single wall of paintings under the line “Look closely, at any hour”': (
    'EPRIS Museum: la schermata iniziale, un’unica parete di dipinti sotto la frase «Look closely, at any hour»',
    'EPRIS Museum : l’écran d’accueil, un seul mur de tableaux sous la phrase « Look closely, at any hour »',
    'EPRIS Museum: der Startbildschirm, eine einzige Wand mit Gemälden unter der Zeile „Look closely, at any hour“'),
'TaxTech in Italian on two iPhones: the opening screen over a spiral staircase, and a QR payment screen': (
    'TaxTech in italiano su due iPhone: la schermata iniziale sopra una scala a chiocciola e la schermata di pagamento con QR',
    'TaxTech en italien sur deux iPhone : l’écran d’accueil au-dessus d’un escalier en colimaçon et l’écran de paiement par QR code',
    'TaxTech auf Italienisch auf zwei iPhones: der Startbildschirm über einer Wendeltreppe und der QR-Zahlungsbildschirm'),
'TeachEd for iPhone and iPad: the app icon': (
    'TeachEd per iPhone e iPad: l’icona dell’app',
    'TeachEd pour iPhone et iPad : l’icône de l’app',
    'TeachEd für iPhone und iPad: das App-Symbol'),
'EPRIS Journal: the essay “One Dot Among a Million Stars: Yayoi Kusama, 1929–2026”, a mirror room of yellow polka-dot pumpkins above the headline': (
    'EPRIS Journal: il saggio «One Dot Among a Million Stars: Yayoi Kusama, 1929–2026», una stanza a specchi con zucche gialle a pois sopra il titolo',
    'EPRIS Journal : l’essai « One Dot Among a Million Stars: Yayoi Kusama, 1929–2026 », une salle de miroirs aux citrouilles jaunes à pois au-dessus du titre',
    'EPRIS Journal: der Essay „One Dot Among a Million Stars: Yayoi Kusama, 1929–2026“, ein Spiegelraum mit gelben gepunkteten Kürbissen über der Überschrift'),
'Heritage associations and networks': (
    'Associazioni e reti per il patrimonio',
    'Associations et réseaux du patrimoine',
    'Vereine und Netzwerke für Kulturerbe'),
'Member of two French associations that research cultural heritage and keep it close to lived places and public conversation. Also a member of Europa Nostra, the European voice of civil society committed to cultural heritage.': (
    'Membro di due associazioni francesi che studiano il patrimonio culturale e lo tengono vicino ai luoghi vissuti e al dibattito pubblico. Membro anche di Europa Nostra, la voce europea della società civile impegnata per il patrimonio culturale.',
    'Membre de deux associations françaises qui étudient le patrimoine culturel et le gardent proche des lieux vécus et du débat public. Également membre d’Europa Nostra, la voix européenne de la société civile engagée pour le patrimoine culturel.',
    'Mitglied in zwei französischen Vereinen, die Kulturerbe erforschen und es nah an den gelebten Orten und am öffentlichen Gespräch halten. Außerdem Mitglied von Europa Nostra, der europäischen Stimme der Zivilgesellschaft für das kulturelle Erbe.'),
}

MONTHS = {
    "it": ["gen","feb","mar","apr","mag","giu","lug","ago","set","ott","nov","dic"],
    "fr": ["janv.","févr.","mars","avr.","mai","juin","juil.","août","sept.","oct.","nov.","déc."],
    "de": ["Jan.","Feb.","März","Apr.","Mai","Juni","Juli","Aug.","Sept.","Okt.","Nov.","Dez."],
}
LANGS = {
    "it": dict(name="Italiano", short="IT", locale="it_IT", idx=0),
    "fr": dict(name="Français", short="FR", locale="fr_FR", idx=1),
    "de": dict(name="Deutsch", short="DE", locale="de_DE", idx=2),
}
