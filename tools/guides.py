#!/usr/bin/env python3
"""Génère child-online-safety/guides.html (5 langues) avec l'en-tête, le style et le pied de page de la page principale.
Usage : python tools/guides.py  (liens vérifiés le 26.12.2026)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = (ROOT / "child-online-safety" / "index.html").read_text(encoding="utf-8")
LANGS = ("en", "fr", "de", "it", "es")


def T(*v):
    assert len(v) == 5, v
    return "".join(f'<span lang="{c}">{x}</span>' for c, x in zip(LANGS, v))


def ul(*items):
    return "<ul>" + "".join(f"<li>{T(*i)}</li>" for i in items) + "</ul>"


def p(*v):
    return f"<p>{T(*v)}</p>"


def h3(*v):
    return f"<h3>{T(*v)}</h3>"


def btn(url, *label):
    text = T(*label) if len(label) == 5 else label[0]
    return f'<a class="btn" href="{url}" target="_blank" rel="noopener noreferrer">{text}</a>'


def btns(*b):
    return '<div class="btns">' + "".join(b) + "</div>"


def section(i, title, *body):
    return f'<section id="{i}"><h2>{T(*title)}</h2>' + "".join(body) + "</section>"


WHAT = ("What to do", "Que faire", "Was tun", "Cosa fare", "Qué hacer")
PARENTS = ("Parental controls", "Contrôle parental", "Kindersicherung", "Controllo parentale", "Control parental")
GAMES = ("Games and messaging", "Jeux et messageries", "Spiele und Messenger", "Giochi e messaggistica", "Juegos y mensajería")
HELP = ("Help by country", "Aide par pays", "Hilfe nach Land", "Aiuto per paese", "Ayuda por país")
TEACH = ("Teachers and posters", "Enseignants et affiches", "Schule und Plakate", "Insegnanti e manifesti", "Docentes y carteles")
AGES = ("By age", "Par âge", "Nach Alter", "Per età", "Por edad")
LAWS = ("Laws, dates and figures", "Lois, dates et chiffres", "Gesetze, Termine und Zahlen", "Leggi, date e cifre", "Leyes, fechas y cifras")

SECTIONS = [
    section("what", WHAT,
        h3("Cyberbullying", "Cyberharcèlement", "Cybermobbing", "Cyberbullismo", "Ciberacoso"),
        ul(("Do not reply, even to defend yourself.", "Ne pas répondre, même pour se défendre.", "Nicht antworten, auch nicht zur Verteidigung.", "Non rispondere, nemmeno per difendersi.", "No respondas, ni siquiera para defenderte."),
           ("Keep proof: screenshots with the date, the account name and the link.", "Garder les preuves : captures d’écran avec la date, le nom du compte et le lien.", "Beweise sichern: Screenshots mit Datum, Kontoname und Link.", "Conservare le prove: schermate con data, nome dell’account e link.", "Guarda pruebas: capturas con la fecha, el nombre de la cuenta y el enlace."),
           ("Block and report the account on the platform.", "Bloquer et signaler le compte sur la plateforme.", "Das Konto auf der Plattform blockieren und melden.", "Bloccare e segnalare l’account sulla piattaforma.", "Bloquea y denuncia la cuenta en la plataforma."),
           ("Tell a trusted adult; if it involves school, tell the school.", "En parler à un adulte de confiance ; si l’école est concernée, la prévenir.", "Einer Vertrauensperson davon erzählen; betrifft es die Schule, die Schule informieren.", "Parlarne con un adulto di fiducia; se riguarda la scuola, avvisarla.", "Cuéntaselo a un adulto de confianza; si afecta al colegio, avísalo."),
           ("Threats or violence: call the police.", "Menaces ou violence : appeler la police.", "Drohungen oder Gewalt: die Polizei rufen.", "Minacce o violenza: chiamare la polizia.", "Amenazas o violencia: llama a la policía.")),
        h3("Blackmail over images", "Chantage avec des images", "Erpressung mit Bildern", "Ricatto con immagini", "Chantaje con imágenes"),
        ul(("Do not pay and do not send anything more.", "Ne pas payer et ne rien envoyer de plus.", "Nicht bezahlen und nichts weiter schicken.", "Non pagare e non inviare altro.", "No pagues y no envíes nada más."),
           ("Stop answering, but keep the messages and account names.", "Cesser de répondre, mais garder les messages et les noms de comptes.", "Nicht mehr antworten, aber Nachrichten und Kontonamen aufbewahren.", "Smettere di rispondere, ma conservare messaggi e nomi degli account.", "Deja de responder, pero conserva los mensajes y los nombres de las cuentas."),
           ("It is not the child’s fault: say it clearly.", "Ce n’est pas la faute de l’enfant : le dire clairement.", "Das Kind trägt keine Schuld: sagen Sie es deutlich.", "La colpa non è del bambino: ditelo chiaramente.", "No es culpa del menor: dilo con claridad."),
           ("Report to the police and ask a helpline for help.", "Porter plainte à la police et demander l’aide d’une ligne d’écoute.", "Bei der Polizei melden und eine Beratungsstelle um Hilfe bitten.", "Denunciare alla polizia e chiedere aiuto a una linea di ascolto.", "Denuncia a la policía y pide ayuda a una línea de atención.")),
        btns(btn("https://takeitdown.ncmec.org/", "Take It Down: remove images of under-18s", "Take It Down : faire retirer des images de mineurs", "Take It Down: Bilder von Minderjährigen entfernen", "Take It Down: rimuovere immagini di minorenni", "Take It Down: retirar imágenes de menores"))),
    section("controls", PARENTS,
        p("Set the controls together with your child and explain why. No tool replaces talking.", "Réglez le contrôle parental avec votre enfant et expliquez pourquoi. Aucun outil ne remplace la discussion.", "Richten Sie die Kindersicherung gemeinsam mit Ihrem Kind ein und erklären Sie, warum. Kein Werkzeug ersetzt das Gespräch.", "Impostate i controlli insieme a vostro figlio e spiegate il perché. Nessuno strumento sostituisce il dialogo.", "Configura el control con tu hijo y explícale por qué. Ninguna herramienta sustituye a la conversación."),
        h3("Phones and computers", "Téléphones et ordinateurs", "Handys und Computer", "Telefoni e computer", "Móviles y ordenadores"),
        btns(btn("https://safety.google/families/", "Google · Android"), btn("https://www.apple.com/families/", "Apple · iPhone, iPad, Mac"), btn("https://www.microsoft.com/en-us/microsoft-365/family-safety", "Microsoft · Windows, Xbox")),
        h3("Social networks", "Réseaux sociaux", "Soziale Netzwerke", "Social network", "Redes sociales"),
        btns(btn("https://familycenter.meta.com/", "Instagram, Facebook"), btn("https://www.tiktok.com/safety/en/guardians-guide", "TikTok"), btn("https://parents.snapchat.com/", "Snapchat"), btn("https://discord.com/safety-parents", "Discord")),
        btns(btn("https://better-internet-for-kids.europa.eu/en/learning-corners/parents-and-caregivers/parental-controls/social-media", "EU guide to these settings", "Guide de l’UE sur ces réglages", "EU-Leitfaden zu diesen Einstellungen", "Guida UE a queste impostazioni", "Guía de la UE sobre estos ajustes"))),
    section("games", GAMES,
        ul(("Allow chat and voice with friends only, never with strangers.", "Autoriser le chat et la voix avec les amis seulement, jamais avec des inconnus.", "Chat und Sprache nur mit Freunden erlauben, nie mit Unbekannten.", "Consentire chat e voce solo con gli amici, mai con sconosciuti.", "Permite chat y voz solo con amigos, nunca con desconocidos."),
           ("Make the account private and turn location sharing off.", "Mettre le compte en privé et couper le partage de position.", "Konto auf privat stellen und Standortfreigabe ausschalten.", "Rendere privato l’account e disattivare la posizione.", "Pon la cuenta en privado y desactiva la ubicación."),
           ("Require your approval for purchases.", "Exiger votre accord pour les achats.", "Käufe nur mit Ihrer Zustimmung zulassen.", "Richiedere la vostra approvazione per gli acquisti.", "Exige tu aprobación para las compras."),
           ("Choose who can add the child to group chats.", "Choisir qui peut ajouter l’enfant à un groupe.", "Festlegen, wer das Kind zu Gruppen hinzufügen darf.", "Scegliere chi può aggiungere il bambino ai gruppi.", "Elige quién puede añadir al menor a grupos."),
           ("Show the child how to block and report.", "Montrer à l’enfant comment bloquer et signaler.", "Dem Kind zeigen, wie man blockiert und meldet.", "Mostrare al bambino come bloccare e segnalare.", "Enséñale a bloquear y denunciar.")),
        btns(btn("https://safety.epicgames.com/parental-controls", "Fortnite · Epic Games"), btn("https://about.roblox.com/newsroom/2025/04/new-parental-controls-on-roblox", "Roblox"), btn("https://www.playstation.com/en-us/parental-controls/", "PlayStation"), btn("https://www.nintendo.com/us/mobile-apps/parental-controls/", "Nintendo"), btn("https://better-internet-for-kids.europa.eu/en/learning-corners/parents-and-caregivers/parental-controls/gaming", "Xbox, Minecraft · BIK (EU)"))),
    section("countries", HELP,
        p("Free helplines for children and teenagers. In immediate danger, call 112 (Europe) or your emergency number.", "Lignes d’aide gratuites pour les enfants et les adolescents. En cas de danger immédiat, appelez le 112 (Europe) ou votre numéro d’urgence.", "Kostenlose Beratung für Kinder und Jugendliche. Bei akuter Gefahr 112 (Europa) oder die Notrufnummer wählen.", "Linee gratuite per bambini e adolescenti. In caso di pericolo immediato chiamate il 112 (Europa) o il numero di emergenza.", "Líneas gratuitas para niños y adolescentes. Ante un peligro inmediato, llama al 112 (Europa) o a tu número de emergencia."),
        btns(btn("https://www.147.ch/", "CH · 147"), btn("https://e-enfance.org/", "FR · 3018"), btn("https://www.nummergegenkummer.de/", "DE · 116 111"), btn("https://www.rataufdraht.at/", "AT · 147"), btn("https://azzurro.it/", "IT · 19696"), btn("https://www.anar.org/", "ES · 900 20 20 10"), btn("https://www.childline.org.uk/", "UK · 0800 1111"), btn("https://kidshelpphone.ca/", "CA · 1-800-668-6868")),
        btns(btn("https://childhelplineinternational.org/helplines/", "All other countries", "Tous les autres pays", "Alle anderen Länder", "Tutti gli altri paesi", "Todos los demás países"))),
]

POSTERS = [
    (("Something online worries you?", "Quelque chose en ligne t’inquiète ?", "Macht dir etwas online Sorgen?", "Qualcosa online ti preoccupa?", "¿Algo en internet te preocupa?"),
     ("Tell an adult you trust. You are not in trouble.", "Parles-en à un adulte de confiance. Tu ne seras pas puni.", "Erzähl es einer Person, der du vertraust. Du bekommst keinen Ärger.", "Parlane con un adulto di fiducia. Non sei nei guai.", "Cuéntaselo a un adulto de confianza. No has hecho nada malo.")),
    (("Before you send, think.", "Avant d’envoyer, réfléchis.", "Erst denken, dann senden.", "Prima di inviare, pensa.", "Antes de enviar, piensa."),
     ("Once sent, a picture can be copied and shared.", "Une fois envoyée, une image peut être copiée et partagée.", "Ein gesendetes Bild kann kopiert und weitergeleitet werden.", "Una volta inviata, un’immagine può essere copiata e condivisa.", "Una vez enviada, una imagen puede copiarse y compartirse.")),
    (("Nobody has the right to hurt you online.", "Personne n’a le droit de te faire du mal en ligne.", "Niemand darf dich online verletzen.", "Nessuno ha il diritto di farti del male online.", "Nadie tiene derecho a hacerte daño en internet."),
     ("Keep proof, block, report, and tell someone.", "Garde les preuves, bloque, signale et parles-en.", "Beweise sichern, blockieren, melden und darüber reden.", "Conserva le prove, blocca, segnala e parlane.", "Guarda pruebas, bloquea, denuncia y cuéntalo.")),
]

SECTIONS.append(section("teachers", TEACH,
    ul(("Agree on class rules for group chats and pictures.", "Fixer avec la classe des règles pour les groupes et les photos.", "Mit der Klasse Regeln für Gruppenchats und Fotos vereinbaren.", "Concordare in classe regole per i gruppi e le foto.", "Acuerda con la clase normas para grupos y fotos."),
       ("Name one person pupils can go to.", "Désigner une personne que les élèves peuvent aller voir.", "Eine Ansprechperson für die Schülerinnen und Schüler benennen.", "Indicare una persona a cui gli alunni possono rivolgersi.", "Designa una persona a la que el alumnado pueda acudir."),
       ("When a pupil speaks: listen, do not promise secrecy, pass it on to the responsible person.", "Quand un élève se confie : écouter, ne pas promettre le secret, transmettre à la personne responsable.", "Wenn sich ein Kind anvertraut: zuhören, keine Geheimhaltung versprechen, an die zuständige Stelle weitergeben.", "Se un alunno si confida: ascoltare, non promettere il segreto, informare il responsabile.", "Si un alumno se confía: escucha, no prometas secreto y avisa a la persona responsable."),
       ("Never copy or forward intimate images, even as proof.", "Ne jamais copier ni transférer des images intimes, même comme preuve.", "Intime Bilder niemals kopieren oder weiterleiten, auch nicht als Beweis.", "Non copiare né inoltrare mai immagini intime, nemmeno come prova.", "Nunca copies ni reenvíes imágenes íntimas, ni como prueba.")),
    '<div class="btns"><button type="button" class="btn p" onclick="document.body.classList.add(\'pp\');window.print();document.body.classList.remove(\'pp\')">'
    + T("Print the 3 posters", "Imprimer les 3 affiches", "Die 3 Plakate drucken", "Stampa i 3 manifesti", "Imprimir los 3 carteles") + "</button></div>",
    '<div class="posters">' + "".join(f'<div class="poster"><b>{T(*a)}</b><p>{T(*b)}</p><p class="nums">CH 147 · FR 3018 · DE 116 111 · AT 147 · IT 19696 · ES 900 20 20 10</p><small>thethreatwatch.com/child-online-safety</small></div>' for a, b in POSTERS) + "</div>"))

SECTIONS.append(section("ages", AGES,
    h3("Under 7", "Moins de 7 ans", "Unter 7", "Meno di 7 anni", "Menos de 7 años"),
    p("Screens together, apps you have chosen, no chat.", "Écrans ensemble, applications choisies par vous, pas de chat.", "Bildschirme gemeinsam nutzen, von Ihnen ausgewählte Apps, kein Chat.", "Schermi insieme, app scelte da voi, niente chat.", "Pantallas en compañía, aplicaciones elegidas por ti, sin chat."),
    h3("7 to 10", "7 à 10 ans", "7 bis 10", "Da 7 a 10", "De 7 a 10"),
    p("Simple rules: no name, school or photo to strangers; come and tell when something feels odd.", "Des règles simples : ni nom, ni école, ni photo à des inconnus ; venir le dire quand quelque chose semble bizarre.", "Einfache Regeln: Unbekannten weder Name noch Schule noch Foto geben; Bescheid sagen, wenn etwas komisch ist.", "Regole semplici: niente nome, scuola o foto agli sconosciuti; dirlo quando qualcosa sembra strano.", "Reglas sencillas: ni nombre, ni colegio, ni fotos a desconocidos; avisar cuando algo resulte raro."),
    h3("11 to 13", "11 à 13 ans", "11 bis 13", "Da 11 a 13", "De 11 a 13"),
    p("First phone: agree on times, apps and groups. Talk about rumours, pictures and fake profiles.", "Premier téléphone : convenir des horaires, des applications et des groupes. Parler des rumeurs, des photos et des faux profils.", "Erstes Handy: Zeiten, Apps und Gruppen vereinbaren. Über Gerüchte, Bilder und falsche Profile sprechen.", "Primo telefono: concordare orari, app e gruppi. Parlare di voci, foto e profili falsi.", "Primer móvil: acordad horarios, aplicaciones y grupos. Hablad de rumores, fotos y perfiles falsos."),
    h3("14 to 17", "14 à 17 ans", "14 bis 17", "Da 14 a 17", "De 14 a 17"),
    p("More freedom, open door: talk about sextortion, deepfakes, consent and the law.", "Plus de liberté, porte ouverte : parler de sextorsion, de deepfakes, de consentement et de la loi.", "Mehr Freiheit, offene Tür: über Sextortion, Deepfakes, Einverständnis und das Gesetz sprechen.", "Più libertà, porta aperta: parlare di sextortion, deepfake, consenso e legge.", "Más libertad y puerta abierta: hablad de sextorsión, deepfakes, consentimiento y la ley.")))

SECTIONS.append(section("laws", LAWS,
    h3("Some key texts", "Quelques textes clés", "Wichtige Texte", "Alcuni testi chiave", "Algunos textos clave"),
    ul(("Europe: the Lanzarote Convention protects children against sexual exploitation and abuse.", "Europe : la Convention de Lanzarote protège les enfants contre l’exploitation et les abus sexuels.", "Europa: Die Lanzarote-Konvention schützt Kinder vor sexueller Ausbeutung und Missbrauch.", "Europa: la Convenzione di Lanzarote protegge i minori da sfruttamento e abusi sessuali.", "Europa: el Convenio de Lanzarote protege a los menores contra la explotación y el abuso sexual."),
       ("Switzerland: since 1 July 2024, passing on private sexual content without consent is an offence (art. 197a Criminal Code).", "Suisse : depuis le 1er juillet 2024, transmettre sans accord un contenu sexuel privé est une infraction (art. 197a CP).", "Schweiz: Seit 1. Juli 2024 ist das unbefugte Weiterleiten privater sexueller Inhalte strafbar (Art. 197a StGB).", "Svizzera: dal 1° luglio 2024 inoltrare senza consenso contenuti sessuali privati è reato (art. 197a CP).", "Suiza: desde el 1 de julio de 2024, difundir sin consentimiento contenido sexual privado es delito (art. 197a CP)."),
       ("United Kingdom: Online Safety Act 2023.", "Royaume-Uni : Online Safety Act 2023.", "Vereinigtes Königreich: Online Safety Act 2023.", "Regno Unito: Online Safety Act 2023.", "Reino Unido: Online Safety Act 2023."),
       ("United States: TAKE IT DOWN Act, signed on 19 May 2025.", "États-Unis : TAKE IT DOWN Act, signé le 19 mai 2025.", "USA: TAKE IT DOWN Act, unterzeichnet am 19. Mai 2025.", "Stati Uniti: TAKE IT DOWN Act, firmato il 19 maggio 2025.", "Estados Unidos: TAKE IT DOWN Act, firmada el 19 de mayo de 2025."),
       ("Australia: since 10 December 2025, age-restricted social media must keep under-16s from holding accounts.", "Australie : depuis le 10 décembre 2025, les réseaux sociaux concernés doivent empêcher les moins de 16 ans d’avoir un compte.", "Australien: Seit 10. Dezember 2025 müssen betroffene soziale Netzwerke Konten von unter 16-Jährigen verhindern.", "Australia: dal 10 dicembre 2025 i social soggetti a limite d’età devono impedire agli under 16 di avere un account.", "Australia: desde el 10 de diciembre de 2025, las redes afectadas deben impedir que los menores de 16 tengan cuenta.")),
    btns(btn("https://www.coe.int/en/web/children/lanzarote-convention", "Lanzarote Convention", "Convention de Lanzarote", "Lanzarote-Konvention", "Convenzione di Lanzarote", "Convenio de Lanzarote"), btn("https://www.fedlex.admin.ch/eli/cc/54/757_781_799/en", "Swiss Criminal Code", "Code pénal suisse", "Schweizer Strafgesetzbuch", "Codice penale svizzero", "Código Penal suizo")),
    h3("Dates", "Dates", "Termine", "Date", "Fechas"),
    ul(("9 February 2027: Safer Internet Day.", "9 février 2027 : Safer Internet Day.", "9. Februar 2027: Safer Internet Day.", "9 febbraio 2027: Safer Internet Day.", "9 de febrero de 2027: Día de Internet Segura."),
       ("18 November: European day against the sexual exploitation and abuse of children.", "18 novembre : journée européenne contre l’exploitation et les abus sexuels des enfants.", "18. November: Europäischer Tag gegen sexuelle Ausbeutung und Missbrauch von Kindern.", "18 novembre: giornata europea contro lo sfruttamento e l’abuso sessuale dei minori.", "18 de noviembre: día europeo contra la explotación y el abuso sexual de menores."),
       ("20 November: World Children’s Day.", "20 novembre : Journée mondiale de l’enfance.", "20. November: Weltkindertag.", "20 novembre: Giornata mondiale dell’infanzia.", "20 de noviembre: Día Mundial de la Infancia.")),
    h3("Figures", "Chiffres", "Zahlen", "Cifre", "Cifras"),
    p("In 2025 the US CyberTipline (NCMEC) received 21.3 million reports. A report is not a victim, and reporting rules differ between countries, so we do not compare continents.", "En 2025, la CyberTipline américaine (NCMEC) a reçu 21,3 millions de signalements. Un signalement n’est pas une victime, et les règles diffèrent d’un pays à l’autre : nous ne comparons donc pas les continents.", "2025 gingen bei der US-CyberTipline (NCMEC) 21,3 Millionen Meldungen ein. Eine Meldung ist kein Opfer, und die Meldepflichten unterscheiden sich je nach Land; deshalb vergleichen wir keine Kontinente.", "Nel 2025 la CyberTipline statunitense (NCMEC) ha ricevuto 21,3 milioni di segnalazioni. Una segnalazione non è una vittima e le regole cambiano da un paese all’altro: per questo non confrontiamo i continenti.", "En 2025, la CyberTipline de EE. UU. (NCMEC) recibió 21,3 millones de avisos. Un aviso no es una víctima y las normas cambian según el país: por eso no comparamos continentes."),
    btns(btn("https://www.missingkids.org/cybertiplinedata", "NCMEC"), btn("https://www.iwf.org.uk/media/upbjgpib/iwf_ar25_executivesummary_digital.pdf", "IWF 2025"), btn("https://inhope.org/", "INHOPE"))))

CSS = (".toc{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 20px}.posters{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:18px 0}"
       ".poster{border:2px solid var(--blue);border-radius:14px;padding:20px;text-align:center}.poster b{display:block;font-size:22px;line-height:1.25}.poster .nums{font-weight:700;font-size:15px}.poster small{color:var(--muted)}"
       "button.btn{font:600 15px var(--sans);cursor:pointer}@media(max-width:760px){.posters{grid-template-columns:1fr}}"
       "@media print{.pp{background:#fff;color:#000}.pp header,.pp footer,.pp [data-social],.pp .wrap>:not(section),.pp main>:not(section),.pp section:not(#teachers),.pp #teachers>:not(.posters){display:none!important}"
       ".pp section{border:0}.pp .posters{display:block}.pp .poster{break-after:page;border-color:#000;padding:80px 30px;margin:0;color:#000}.pp .poster b{font-size:44px}.pp .poster p{font-size:24px;color:#000;margin:30px auto}}")

TITLE = ("Guides to protect children online", "Guides pour protéger les enfants en ligne", "Ratgeber: Kinder online schützen", "Guide per proteggere i minori online", "Guías para proteger a los menores en internet")
head = BASE[:BASE.index("<body")]
head = re.sub(r"<title>.*?</title>", "<title>Guides to protect children online | The Threat Watch</title>", head)
head = re.sub(r'(<meta name="description" content=")[^"]*', r"\1What to do, parental controls, games, helplines by country, posters, advice by age, laws and dates. In 5 languages.", head)
head = head.replace('href="https://thethreatwatch.com/child-online-safety/"', 'href="https://thethreatwatch.com/child-online-safety/guides.html"').replace("</style>", CSS + "</style>")
header = BASE[BASE.index("<body"):BASE.index("<main")]
main_tag = re.search(r"<main[^>]*>", BASE).group(0)
toc = '<nav class="toc">' + "".join(f'<a class="btn" href="{h}">{T(*t)}</a>' for h, t in
    [("./", ("← Report and get help", "← Signaler et trouver de l’aide", "← Melden und Hilfe finden", "← Segnalare e trovare aiuto", "← Denunciar y pedir ayuda")),
     ("#what", WHAT), ("#controls", PARENTS), ("#games", GAMES), ("#countries", HELP), ("#teachers", TEACH), ("#ages", AGES), ("#laws", LAWS)]) + "</nav>"
intro = f"<h1>{T(*TITLE)}</h1>" + toc
page = head + header + main_tag + intro + "".join(SECTIONS) + BASE[BASE.index("</main>"):]
(ROOT / "child-online-safety" / "guides.html").write_text(page, encoding="utf-8")

# lien depuis la page principale (une seule fois)
if 'href="guides.html"' not in BASE:
    link = ('<div class="btns" style="margin:0 0 22px"><a class="btn p" href="guides.html">'
            + T("Guides: what to do, parental controls, games, posters", "Guides : que faire, contrôle parental, jeux, affiches", "Ratgeber: was tun, Kindersicherung, Spiele, Plakate", "Guide: cosa fare, controllo parentale, giochi, manifesti", "Guías: qué hacer, control parental, juegos, carteles") + "</a></div>")
    i = BASE.index('class="acts"')
    i = BASE.rindex("<", 0, i)
    (ROOT / "child-online-safety" / "index.html").write_text(BASE[:i] + link + BASE[i:], encoding="utf-8")
print("ok", len(page))
