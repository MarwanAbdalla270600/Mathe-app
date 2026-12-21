"""Lernmodule (Theorie) für die BHS-Kapitel nach den offiziellen SRDP-Katalogen erzeugen.

Ein Modul je Kapitel aus curriculum/bhs.yaml (siehe bhs-catalog.py); jede Kompetenz wird in einem
Abschnitt erklärt. Gleiche Inhalte mehrerer Cluster (z. B. Finanzmathematik HAK/HUM) teilen sich den Text.
Aufruf: python3 import/theorygen-bhs.py
"""
import json, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / 'theory' / 'bhs'
q = lambda s: json.dumps(s, ensure_ascii=False)

# ---------------------------------------------------------------- gemeinsame Bausteine
S = {}  # Schlüssel -> (Überschrift, Text, Merksatz|None)
S['fehler'] = ('Absoluter und relativer Fehler',
    r'Absoluter Fehler = Näherungswert − exakter Wert (mit Einheit). Relativer Fehler = absoluter Fehler : exakter Wert, meist in Prozent angegeben. Der relative Fehler macht Messungen unterschiedlicher Größenordnung vergleichbar.',
    r'$\text{rel. Fehler} = \frac{x_{\text{Näherung}} - x}{x}$')
S['komplex'] = ('Komplexe Zahlen',
    r'$z = a + b\,\mathrm{i}$ mit $\mathrm{i}^2 = -1$. Darstellung in der Gauß’schen Zahlenebene, in Polarform $z = r \cdot (\cos\varphi + \mathrm{i}\sin\varphi)$ mit $r = \sqrt{a^2 + b^2}$. Beim Multiplizieren werden die Beträge multipliziert und die Winkel addiert.',
    None)
S['dreieck'] = ('Allgemeines Dreieck: Sinus- und Cosinussatz',
    r'Sinussatz $\frac{a}{\sin\alpha} = \frac{b}{\sin\beta} = \frac{c}{\sin\gamma}$ (zwei Winkel und eine Seite, oder zwei Seiten und ein gegenüberliegender Winkel). Cosinussatz $c^2 = a^2 + b^2 - 2ab\cos\gamma$ (zwei Seiten und eingeschlossener Winkel, oder drei Seiten). Flächeninhalt $A = \frac{1}{2}ab\sin\gamma$.',
    r'$c^2 = a^2 + b^2 - 2ab\cos\gamma$')
S['explog'] = ('Exponential- und Logarithmusgleichungen',
    r'$a^x = b \Leftrightarrow x = \frac{\ln b}{\ln a}$. Kompliziertere Gleichungen (z. B. $2^x = x + 3$) löst man mit Technologie und prüft, welche Lösungen im Kontext sinnvoll sind.',
    None)
S['vektor'] = ('Vektoren',
    r'Ein Vektor beschreibt eine Verschiebung: $\overrightarrow{AB} = B - A$. Betrag $|\vec v| = \sqrt{v_1^2 + v_2^2}$, Einheitsvektor $\vec v_0 = \frac{\vec v}{|\vec v|}$. Skalarprodukt $\vec a \cdot \vec b = a_1 b_1 + a_2 b_2$; $\vec a \perp \vec b \Leftrightarrow \vec a \cdot \vec b = 0$. Winkel: $\cos\varphi = \frac{\vec a \cdot \vec b}{|\vec a| \cdot |\vec b|}$. Geraden: $X = P + t \cdot \vec g$.',
    r'$\cos\varphi = \frac{\vec a \cdot \vec b}{|\vec a|\,|\vec b|}$')
S['quadkomplex'] = ('Quadratische Gleichungen mit komplexen Lösungen',
    r'$x^2 + px + q = 0$ hat die Lösungen $x = -\frac{p}{2} \pm \sqrt{\frac{p^2}{4} - q}$. Ist die Diskriminante negativ, gibt es zwei konjugiert komplexe Lösungen $a \pm b\,\mathrm{i}$.',
    None)
S['lgsmatrix'] = ('Gleichungssysteme in Matrizenschreibweise',
    r'Ein LGS schreibt man kompakt als $A \cdot \vec x = \vec b$. Ist $A$ invertierbar, ist $\vec x = A^{-1} \cdot \vec b$ (mit Technologie). Keine oder unendlich viele Lösungen, wenn $\det A = 0$.',
    r'$\vec x = A^{-1}\vec b$')
S['umkehr'] = ('Funktion und Umkehrfunktion',
    r'Die Umkehrfunktion $f^{-1}$ ordnet jedem Funktionswert wieder das Argument zu. Ihr Graph entsteht durch Spiegelung an der 1. Mediane $y = x$. Berechnung: $y = f(x)$ nach $x$ auflösen, dann $x$ und $y$ tauschen.',
    None)
S['fktypen'] = ('Funktionstypen und ihre Verknüpfung',
    r'Wurzel-, Potenz-, Exponential-, Logarithmus- und Winkelfunktionen erkennt man an typischen Graphen (Definitionsmenge, Asymptoten, Periode). Summen, Produkte und Verkettungen (z. B. $e^{-0{,}1t} \cdot \sin t$ als gedämpfte Schwingung) beschreiben zusammengesetzte Vorgänge.',
    None)
S['sinus'] = ('Modellieren mit Winkelfunktionen',
    r'Allgemeine Sinusfunktion $f(t) = a \cdot \sin(b \cdot t + c) + d$: Amplitude $|a|$, Periode $\frac{2\pi}{b}$, Frequenz $\frac{b}{2\pi}$, Verschiebung $d$ nach oben. Periodische Vorgänge (Temperatur, Gezeiten, Wechselstrom) werden so modelliert; Polynomfunktionen beschreiben Profile und Bahnen.',
    r'$T = \frac{2\pi}{b}$')
S['logskala'] = ('Logarithmische Skalierung',
    r'Auf einer logarithmischen Achse haben Zehnerpotenzen gleiche Abstände. Exponentielle Zusammenhänge erscheinen dort als Gerade. Beispiele: Dezibel, pH-Wert, Richterskala – plus 1 Einheit bedeutet Faktor 10.',
    None)
S['asympt'] = ('Asymptotisches Verhalten',
    r'Sättigungsfunktionen wie $f(t) = S - c \cdot e^{-kt}$ nähern sich der Asymptote $y = S$, Abklingfunktionen wie $f(t) = c \cdot e^{-kt}$ der Asymptote $y = 0$. Unstetigkeitsstellen (Sprünge, Polstellen) zeigen sich bei abschnittsweise definierten und gebrochen rationalen Funktionen.',
    None)
S['abl2'] = ('Weitere Ableitungsregeln',
    r'$(\sin x)' + "'" + r' = \cos x$, $(\cos x)' + "'" + r' = -\sin x$, $(\ln x)' + "'" + r' = \frac{1}{x}$, $(e^{kx})' + "'" + r' = k\,e^{kx}$. Produktregel $(u v)' + "'" + r' = u' + "'" + r'v + u v' + "'" + r'$, Kettenregel $f(g(x))' + "'" + r' = f' + "'" + r'(g(x)) \cdot g' + "'" + r'(x)$.',
    None)
S['stamm2'] = ('Weitere Stammfunktionen',
    r'$\int \sin x\,\mathrm{d}x = -\cos x + C$, $\int \cos x\,\mathrm{d}x = \sin x + C$, $\int e^{kx}\,\mathrm{d}x = \frac{1}{k}e^{kx} + C$, $\int \frac{1}{x}\,\mathrm{d}x = \ln|x| + C$.',
    None)
S['diffanw'] = ('Differentialrechnung in Anwendungen',
    r'Aus dem Text eine Funktion aufstellen, die passende Ableitung bilden und das Ergebnis im Kontext deuten: Steigung als Änderungsrate, Nullstellen von $f' + "'" + r'$ als Extremstellen (Optimierung), Nullstellen von $f' + "''" + r'$ als Wendestellen (stärkste Zu- oder Abnahme).',
    None)
S['intanw'] = ('Integralrechnung in Anwendungen',
    r'Integrale berechnen Gesamtmengen aus Raten, Flächen zwischen Kurven $\int_a^b (f - g)\,\mathrm{d}x$, Mittelwerte $\frac{1}{b - a}\int_a^b f\,\mathrm{d}x$ und Rotationsvolumen $V = \pi \int_a^b f(x)^2\,\mathrm{d}x$.',
    r'$V = \pi \int_a^b f(x)^2\,\mathrm{d}x$')
S['dgl'] = ('Differentialgleichungen als Modelle',
    r'$y' + "'" + r' = k \cdot y$: die Änderung ist proportional zum Bestand (exponentielles Wachstum, $y = C e^{kx}$). $y' + "'" + r' = k \cdot (S - y)$: die Änderung ist proportional zum Restbestand (beschränktes Wachstum, $y = S - C e^{-kx}$).',
    None)
S['dgllos'] = ('Trennen der Variablen',
    r'$\frac{\mathrm{d}y}{\mathrm{d}x} = g(x) \cdot h(y)$ umformen zu $\int \frac{1}{h(y)}\,\mathrm{d}y = \int g(x)\,\mathrm{d}x$, beide Seiten integrieren, nach $y$ auflösen und die Konstante mit der Anfangsbedingung bestimmen.',
    None)
S['nvparam'] = ('Normalverteilung: Parameter aus Bedingungen',
    r'Ist eine Wahrscheinlichkeit gegeben, rechnet man über die Standardnormalverteilung zurück: $z = \frac{x - \mu}{\sigma}$ mit $\Phi(z) = P(X \le x)$. Daraus erhält man $\mu = x - z\sigma$ bzw. $\sigma = \frac{x - \mu}{z}$. Dichtefunktion: Glockenkurve, Wendestellen bei $\mu \pm \sigma$.',
    r'$z = \frac{x - \mu}{\sigma}$')
S['mittelw'] = ('Verteilung des Stichprobenmittelwerts',
    r'Sind die Einzelwerte $N(\mu; \sigma)$-verteilt, ist der Mittelwert von $n$ Werten $N\left(\mu; \frac{\sigma}{\sqrt n}\right)$-verteilt. Mittelwerte streuen also weniger als Einzelwerte.',
    r'$\sigma_{\bar x} = \frac{\sigma}{\sqrt n}$')
S['konfidenz'] = ('Konfidenzintervalle',
    r'Zweiseitiges Konfidenzintervall für $\mu$ bei bekanntem $\sigma$: $\bar x \pm z \cdot \frac{\sigma}{\sqrt n}$ (für 95 % ist $z \approx 1{,}96$). Größere Stichproben liefern schmälere Intervalle.',
    r'$\bar x \pm z\frac{\sigma}{\sqrt n}$')
S['reglin'] = ('Lineare Regression und Korrelation',
    r'Die Regressionsgerade $y = kx + d$ ist die Gerade mit der kleinsten Summe der quadrierten Abweichungen (mit Technologie). $k$ gibt die mittlere Änderung von $y$ pro Einheit von $x$ an. Der Korrelationskoeffizient $r \in [-1; 1]$ misst, wie stark der lineare Zusammenhang ist; $r$ nahe $\pm 1$ = starker Zusammenhang. Korrelation bedeutet keine Kausalität.',
    None)
S['regaus'] = ('Ausgleichsfunktionen',
    r'Nichtlineare Ausgleichsfunktionen (quadratisch, kubisch, exponentiell) bestimmt man ebenfalls mit der Methode der kleinsten Quadrate. Der Funktionstyp wird nach dem Verlauf der Punkte und dem Sachzusammenhang gewählt; Prognosen weit außerhalb der Daten sind unsicher.',
    None)
S['regall'] = ('Regression',
    r'Lineare, quadratische, kubische und exponentielle Regressionsfunktionen werden mit Technologie bestimmt. Die Parameter deutet man im Kontext (z. B. $k$ als jährlicher Zuwachs, $a \cdot b^x$ mit $b$ als Wachstumsfaktor). Mit der Funktion lassen sich Werte schätzen oder prognostizieren.',
    None)
S['korr'] = ('Korrelationskoeffizient',
    r'Der Korrelationskoeffizient nach Pearson $r \in [-1; 1]$ misst die Stärke eines linearen Zusammenhangs: $r > 0$ gleichsinnig, $r < 0$ gegensinnig, $r \approx 0$ kein linearer Zusammenhang. Ein hoher Wert beweist keinen ursächlichen Zusammenhang.',
    None)
S['matmod'] = ('Matrizen als Modell',
    r'Tabellen (z. B. Verkaufszahlen nach Filiale und Produkt) schreibt man als Matrix. Das Produkt Matrix mal Preisvektor liefert z. B. den Umsatz je Filiale. Zeilen und Spalten immer im Kontext benennen.',
    None)
S['matrech'] = ('Rechnen mit Matrizen',
    r'Addition elementweise; Produkt $A \cdot B$ nur, wenn Spaltenzahl von $A$ = Zeilenzahl von $B$ ($m \times n$ mal $n \times p$ ergibt $m \times p$). Die Inverse $A^{-1}$ mit $A \cdot A^{-1} = E$ bestimmt man mit Technologie.',
    None)
S['gozinto'] = ('Gozinto-Graph und Bedarfsrechnung',
    r'Der Gozinto-Graph zeigt, wie viele Einheiten eines Rohstoffs bzw. Zwischenprodukts in ein Produkt eingehen. Bedarfsmatrizen multipliziert man stufenweise: Rohstoffbedarf = (Rohstoff→Zwischenprodukt) · (Zwischenprodukt→Endprodukt) · Produktionsvektor.',
    None)
S['zeitachse'] = ('Zahlungen auf der Zeitachse',
    r'Jede Zahlung wird mit Betrag und Zeitpunkt auf der Zeitachse eingetragen. Vergleichen darf man Zahlungen nur, wenn sie auf denselben Zeitpunkt auf- oder abgezinst sind.',
    None)
S['zinseszins'] = ('Zinseszins: Barwert und Endwert',
    r'Endwert $K_n = K_0 \cdot q^n$, Barwert $K_0 = K_n \cdot q^{-n}$ mit $q = 1 + i$. Äquivalenter unterjähriger Zinssatz: $i_m = \sqrt[m]{1 + i} - 1$. Zinssatz und Laufzeit lassen sich durch Umformen bzw. mit Logarithmen bestimmen.',
    r'$K_n = K_0 \cdot (1 + i)^n$')
S['rente'] = ('Rentenrechnung',
    r'Nachschüssige Rente: Endwert $E = R \cdot \frac{q^n - 1}{q - 1}$, Barwert $B = R \cdot \frac{q^n - 1}{q - 1} \cdot \frac{1}{q^n}$. Vorschüssig: jeweils mit $q$ multiplizieren. Grundlage ist die geometrische Reihe.',
    r'$E = R \cdot \frac{q^n - 1}{q - 1}$')
S['kredit'] = ('Kredite und Tilgung',
    r'Bei einem Kredit ist der Barwert aller Raten gleich der Kreditsumme. Im Tilgungsplan gilt je Periode: Zinsen = Restschuld · $i$, Tilgung = Rate − Zinsen, neue Restschuld = alte Restschuld − Tilgung. Die Restschuld nach $k$ Raten ist der Barwert der noch offenen Raten.',
    None)
S['aendproz'] = ('Änderungsprozesse',
    r'Linear: konstante Zunahme $f(t) = k t + d$. Exponentiell: konstanter Faktor $f(t) = c \cdot a^t$. Beschränkt: $f(t) = S - c \cdot a^t$ mit $0 < a < 1$, Zunahme proportional zum Restbestand. Logistisch: $f(t) = \frac{S}{1 + c \cdot e^{-kt}}$, S-förmig, die Zunahme ist an der Wendestelle $f = \frac{S}{2}$ am größten.',
    r'$f(t) = \frac{S}{1 + c\,e^{-kt}}$')
S['invest'] = ('Investitionsrechnung',
    r'Kapitalwert = Summe der Barwerte aller Rückflüsse − Anschaffungskosten. Ein positiver Kapitalwert bedeutet, dass sich die Investition beim kalkulierten Zinssatz lohnt. Der interne Zinssatz ist der Zinssatz, bei dem der Kapitalwert null ist (mit Technologie).',
    None)
S['kostmod'] = ('Kosten-, Erlös- und Gewinnfunktionen aufstellen',
    r'Kostenfunktion $K(x)$ (Fixkosten $K(0)$, oft kubisch mit ertragsgesetzlichem Verlauf), Preisfunktion der Nachfrage $p(x)$, Erlös $E(x) = p(x) \cdot x$, Gewinn $G(x) = E(x) - K(x)$. Polynome werden aus gegebenen Punkten mit einem Gleichungssystem bestimmt.',
    r'$G(x) = E(x) - K(x)$')
S['kostdeut'] = ('Verläufe deuten',
    r'Gewinnschwelle und Gewinngrenze sind die Nullstellen von $G$, das Gewinnmaximum liegt bei $G' + "'" + r'(x) = 0$ (Cournot’scher Punkt: Menge und Preis $p(x)$). Die Kostenkehre ist die Wendestelle von $K$: ab dort steigen die Kosten progressiv. Der Höchstpreis ist $p(0)$, die Sättigungsmenge die Nullstelle von $p$.',
    None)
S['stueck'] = ('Stückkosten und Preisgrenzen',
    r'Stückkosten $\bar K(x) = \frac{K(x)}{x}$, variable Stückkosten $\bar K_v(x) = \frac{K_v(x)}{x}$. Betriebsoptimum = Minimum von $\bar K$ (langfristige Preisuntergrenze), Betriebsminimum = Minimum von $\bar K_v$ (kurzfristige Preisuntergrenze). Im Betriebsoptimum gilt $K' + "'" + r'(x) = \bar K(x)$.',
    None)
S['grenz'] = ('Grenzfunktionen',
    r'Grenzkosten $K' + "'" + r'(x)$, Grenzerlös $E' + "'" + r'(x)$, Grenzgewinn $G' + "'" + r'(x)$: ungefähr die Änderung bei einer zusätzlichen Mengeneinheit. Umgekehrt erhält man aus der Grenzfunktion durch Integrieren die Funktion selbst; die Integrationskonstante sind z. B. die Fixkosten.',
    r'$K(x) = \int K' + "'" + r'(x)\,\mathrm{d}x + K_{\text{fix}}$')
S['markt'] = ('Angebot und Marktgleichgewicht',
    r'Die Angebotsfunktion $p_A(x)$ steigt, die Nachfragefunktion $p_N(x)$ fällt. Im Marktgleichgewicht gilt $p_A(x) = p_N(x)$: Gleichgewichtsmenge und Gleichgewichtspreis. Liegt der Preis darüber, entsteht ein Angebotsüberhang.',
    None)
S['geomittel'] = ('Mittlere prozentuelle Änderung',
    r'Bei aufeinanderfolgenden Änderungsfaktoren $q_1, \dots, q_n$ ist der mittlere Faktor das geometrische Mittel $\bar q = \sqrt[n]{q_1 \cdots q_n}$, die mittlere Änderung $\bar q - 1$. Das arithmetische Mittel der Prozentsätze wäre falsch.',
    r'$\bar q = \sqrt[n]{q_1 \cdot q_2 \cdots q_n}$')
S['bedingt'] = ('Additionssatz und bedingte Wahrscheinlichkeit',
    r'$P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Bedingte Wahrscheinlichkeit $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$: die Wahrscheinlichkeit von $A$, wenn man schon weiß, dass $B$ eingetreten ist. Vierfeldertafeln und Baumdiagramme helfen beim Ordnen.',
    r'$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$')
S['ungl'] = ('Lineare Ungleichungssysteme',
    r'Jede Ungleichung $ax + by \le c$ beschreibt eine Halbebene; man zeichnet die Randgerade und prüft mit einem Testpunkt, welche Seite gilt. Der Lösungsbereich (Planungsbereich) ist der Durchschnitt aller Halbebenen, meist zusätzlich mit $x \ge 0$, $y \ge 0$.',
    None)
S['linopt'] = ('Lineare Optimierung',
    r'Zielfunktion $Z = ax + by$ aufstellen (Gewinn maximieren oder Kosten minimieren). Das Optimum liegt in einem Eckpunkt des Lösungsbereichs: Zielgerade parallel verschieben oder alle Eckpunkte einsetzen. Liegt die Zielgerade parallel zu einer Randkante, gibt es unendlich viele optimale Lösungen.',
    None)
S['mengen'] = ('Mengen und Venn-Diagramme',
    r'Durchschnitt $A \cap B$ (in beiden), Vereinigung $A \cup B$ (in mindestens einer), Differenz $A \setminus B$ (in $A$, nicht in $B$), Komplement $A' + "'" + r'$. Im Venn-Diagramm werden die Bereiche von innen nach außen befüllt. Es gilt $|A \cup B| = |A| + |B| - |A \cap B|$.',
    r'$|A \cup B| = |A| + |B| - |A \cap B|$')
S['poly4'] = ('Modellieren mit Polynomfunktionen',
    r'Polynomfunktionen bis Grad 4 beschreiben Profile, Bahnen und Verläufe mit mehreren Extremstellen. Grad $n$: höchstens $n$ Nullstellen und $n - 1$ Extremstellen. Die Parameter deutet man im Kontext, z. B. $f(0)$ als Startwert.',
    None)
S['folgen'] = ('Arithmetische und geometrische Folgen',
    r'Arithmetisch: konstante Differenz $a_n = a_1 + (n - 1) \cdot d$, Summe $s_n = \frac{n}{2}(a_1 + a_n)$. Geometrisch: konstanter Quotient $b_n = b_1 \cdot q^{n-1}$, Summe $s_n = b_1 \cdot \frac{q^n - 1}{q - 1}$. Rekursiv: $a_{n+1} = a_n + d$ bzw. $b_{n+1} = b_n \cdot q$.',
    r'$b_n = b_1 \cdot q^{n-1}$')
S['logfkt'] = ('Logarithmusfunktionen',
    r'$f(x) = a \cdot \ln x + b$ bzw. $a \cdot \lg x + b$ wächst immer langsamer und ist nur für $x > 0$ definiert. Sie ist die Umkehrfunktion der Exponentialfunktion und beschreibt z. B. Empfindungsstärken (Lautstärke) oder Zeit bis zum Erreichen eines Werts.',
    None)
S['umkehraufg'] = ('Polynomfunktionen aus Bedingungen aufstellen',
    r'Jede Information wird zu einer Gleichung: Punkt $P(x_0 \mid y_0)$ → $f(x_0) = y_0$; Extremstelle → $f' + "'" + r'(x_0) = 0$; Wendestelle → $f' + "''" + r'(x_0) = 0$; Steigung $k$ → $f' + "'" + r'(x_0) = k$. Für Grad $n$ braucht man $n + 1$ Gleichungen, das LGS löst man mit Technologie.',
    None)
S['zufallsvar'] = ('Diskrete Zufallsvariablen',
    r'Eine Wahrscheinlichkeitsverteilung ordnet jedem Wert $x_i$ eine Wahrscheinlichkeit $p_i$ zu ($\sum p_i = 1$). Erwartungswert $E(X) = \sum x_i p_i$, Varianz $V(X) = \sum (x_i - \mu)^2 p_i$, Standardabweichung $\sigma = \sqrt{V(X)}$. Bei Spielen: $E(X) = 0$ heißt faires Spiel.',
    r'$E(X) = \sum x_i \cdot p_i$')

# ---------------------------------------------------------------- Teil A
A = {
 'A1 1.1': ('Zahlenmengen', r'$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$. Rationale Zahlen sind Brüche (endliche oder periodische Dezimalzahlen), irrationale Zahlen wie $\sqrt 2$ oder $\pi$ haben unendlich viele nicht periodische Stellen. Jede reelle Zahl ist ein Punkt der Zahlengeraden.', None),
 'A1 1.2': ('Gleitkommadarstellung', r'Große und kleine Zahlen schreibt man als $a \cdot 10^k$ mit $1 \le |a| < 10$, z. B. $0{,}00042 = 4{,}2 \cdot 10^{-4}$. Beim Multiplizieren werden die Exponenten addiert.', None),
 'A1 1.3': ('Einheiten und Vorsilben', r'Nano $10^{-9}$, Mikro $10^{-6}$, Milli $10^{-3}$, Kilo $10^3$, Mega $10^6$, Giga $10^9$, Tera $10^{12}$. Bei Flächen und Volumina wird der Faktor quadriert bzw. hoch 3 genommen: $1\,\mathrm{m^2} = 10^4\,\mathrm{cm^2}$, $1\,\mathrm{m^3} = 1000\,\mathrm{L}$.', None),
 'A1 1.4': ('Abschätzen und Runden', r'Vor dem Rechnen grob überschlagen, danach das Ergebnis auf eine sinnvolle Genauigkeit runden: nicht genauer als die Angabe. Zwischenergebnisse nicht runden.', None),
 'A1 1.5': ('Prozent und Promille', r'Prozentwert = Grundwert · Prozentsatz. Eine Zunahme um $p\,\%$ entspricht dem Faktor $1 + \frac{p}{100}$, eine Abnahme dem Faktor $1 - \frac{p}{100}$. Prozentpunkte vergleichen Prozentsätze absolut; 1 ‰ = 0,1 %.', r'$G_{\text{neu}} = G \cdot \left(1 \pm \frac{p}{100}\right)$'),
 'A1 1.6': ('Betrag', r'$|x|$ ist der Abstand von $x$ zu 0 auf der Zahlengeraden; $|a - b|$ ist der Abstand zweier Zahlen. Toleranzen schreibt man als $|x - x_0| \le t$.', None),
 'A2 2.1': ('Terme', r'Ausmultiplizieren, Herausheben und binomische Formeln: $(a \pm b)^2 = a^2 \pm 2ab + b^2$, $(a + b)(a - b) = a^2 - b^2$. Terme im Kontext aufstellen und deuten.', None),
 'A2 2.2': ('Potenzen und Wurzeln', r'$a^m \cdot a^n = a^{m+n}$, $(a^m)^n = a^{mn}$, $a^{-n} = \frac{1}{a^n}$, $a^{\frac{m}{n}} = \sqrt[n]{a^m}$.', None),
 'A2 2.3': ('Logarithmen', r'$\log_a b = x \Leftrightarrow a^x = b$. Regeln: $\log(u v) = \log u + \log v$, $\log\frac{u}{v} = \log u - \log v$, $\log u^r = r \log u$.', r'$\log(u^r) = r\log u$'),
 'A2 2.4': ('Lineare Gleichungen', r'Text in eine Gleichung übersetzen, durch Äquivalenzumformungen lösen und die Lösung im Kontext prüfen und deuten.', None),
 'A2 2.5': ('Elementare Geometrie', r'Satz des Pythagoras $a^2 + b^2 = c^2$, Flächen (Rechteck, Dreieck, Trapez, Kreis $r^2\pi$), Volumina (Prisma und Zylinder $G \cdot h$, Pyramide und Kegel $\frac{1}{3}G h$, Kugel $\frac{4}{3}r^3\pi$). Ähnliche Figuren: Längen im Verhältnis $k$, Flächen $k^2$, Volumina $k^3$.', None),
 'A2 2.6': ('Formeln umformen und deuten', r'Eine Formel nach der gesuchten Größe umformen. Abhängigkeit deuten: direkt proportional (doppelt → doppelt), indirekt proportional (doppelt → halb), quadratisch (doppelt → vierfach).', None),
 'A2 2.7': ('Lineare Gleichungssysteme mit zwei Variablen', r'Zwei Gleichungen, zwei Unbekannte: Einsetzungs-, Gleichsetzungs- oder Additionsverfahren. Geometrisch: Schnittpunkt zweier Geraden. Lösungsfälle: genau eine Lösung (schneidend), keine (parallel), unendlich viele (identisch).', None),
 'A2 2.8': ('Gleichungssysteme mit mehreren Variablen', r'Größere Systeme (etwa beim Aufstellen von Polynomfunktionen) werden aufgestellt und mit Technologie gelöst. Lösungen im Kontext prüfen.', None),
 'A2 2.9': ('Quadratische Gleichungen', r'$ax^2 + bx + c = 0$: $x_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$. Diskriminante $D = b^2 - 4ac$: $D > 0$ zwei, $D = 0$ eine, $D < 0$ keine reelle Lösung.', r'$x_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$'),
 'A2 2.10': ('Exponentialgleichungen', r'$a^{kx} = b$ durch Logarithmieren lösen: $x = \frac{\ln b}{k \ln a}$. Typisch: Wann wird ein bestimmter Wert erreicht?', None),
 'A2 2.11': ('Gleichungen mit Technologie lösen', r'Polynom-, Exponential- und trigonometrische Gleichungen, die man nicht von Hand lösen kann, löst man mit Technologie (z. B. als Schnittpunkt zweier Graphen). Bei Winkelfunktionen gibt es oft unendlich viele Lösungen – nur die im Kontext passenden angeben.', None),
 'A2 2.12': ('Rechtwinkeliges Dreieck', r'$\sin\alpha = \frac{\text{Gegenkathete}}{\text{Hypotenuse}}$, $\cos\alpha = \frac{\text{Ankathete}}{\text{Hypotenuse}}$, $\tan\alpha = \frac{\text{Gegenkathete}}{\text{Ankathete}}$. Steigung in Prozent $= \tan\alpha \cdot 100\,\%$.', None),
 'A3 3.1': ('Funktionsbegriff', r'Eine Funktion ordnet jedem $x$ der Definitionsmenge genau ein $y$ zu. Darstellung als Term, Tabelle, Graph oder Text; Funktionswerte aus dem Graphen ablesen und im Kontext deuten.', None),
 'A3 3.2': ('Lineare Funktionen', r'$f(x) = kx + d$: $d$ ist der Startwert (Achsenabschnitt), $k$ die konstante Änderung pro Einheit. $k = \frac{y_2 - y_1}{x_2 - x_1}$ aus zwei Punkten.', r'$k = \frac{\Delta y}{\Delta x}$'),
 'A3 3.3': ('Potenzfunktionen', r'$f(x) = a \cdot x^n$: gerade Exponenten symmetrisch zur $y$-Achse, ungerade punktsymmetrisch zum Ursprung. Negative Exponenten ($\frac{a}{x}$) haben eine Polstelle bei 0 und die Asymptote $y = 0$.', None),
 'A3 3.4': ('Polynomfunktionen', r'Nullstellen ($f(x) = 0$), Extremstellen ($f' + "'" + r'(x) = 0$), Wendestellen ($f' + "''" + r'(x) = 0$) und Monotoniebereiche bestimmen und im Kontext deuten. Grad $n$: höchstens $n$ Nullstellen.', None),
 'A3 3.5': ('Exponentialfunktionen', r'$f(t) = c \cdot a^t = c \cdot e^{\lambda t}$: Faktor $a > 1$ Wachstum, $0 < a < 1$ Abnahme; $a = 1 + p$. Verdopplungszeit $\frac{\ln 2}{\ln a}$, Halbwertszeit $\frac{\ln 0{,}5}{\ln a}$.', r'$f(t) = c \cdot a^t$'),
 'A3 3.6': ('Lineare und exponentielle Modelle vergleichen', r'Gleiche Differenzen in gleichen Zeitspannen → linear; gleiche Quotienten → exponentiell. Ob ein Modell passt, prüft man an den Daten und an der Plausibilität (exponentielles Wachstum ist auf Dauer unrealistisch).', None),
 'A3 3.7': ('Nullstellen', r'Die Nullstellen von $f$ sind die Lösungen von $f(x) = 0$. Im Kontext: z. B. Zeitpunkt, an dem ein Bestand aufgebraucht ist, oder die Gewinnschwelle.', None),
 'A3 3.8': ('Schnittpunkte', r'Schnittpunkte zweier Graphen: $f(x) = g(x)$ lösen, $y$-Wert einsetzen. Im Kontext: Zeitpunkt oder Menge, bei der zwei Größen gleich sind (z. B. zwei Tarife gleich teuer).', None),
 'A3 3.9': ('Modellieren mit Funktionen', r'Kosten $K(x)$, Erlös $E(x) = p \cdot x$, Gewinn $G(x) = E(x) - K(x)$, Zinseszins $K_0 (1 + i)^n$: aus dem Text den passenden Funktionstyp wählen, Parameter bestimmen und Ergebnisse deuten.', None),
 'A3 3.10': ('Winkelfunktionen', r'Am Einheitskreis: $\cos\varphi$ ist die $x$-, $\sin\varphi$ die $y$-Koordinate. Bogenmaß: $180° = \pi$. $\sin$ und $\cos$ haben die Periode $2\pi$ und Werte zwischen −1 und 1; $f(x) = a \sin(bx)$ hat Amplitude $|a|$ und Periode $\frac{2\pi}{b}$.', None),
 'A4 4.1': ('Grenzwert und Stetigkeit', r'Der Grenzwert beschreibt, welchem Wert sich Funktionswerte annähern. Eine Funktion ist stetig, wenn man ihren Graphen ohne Absetzen zeichnen kann.', None),
 'A4 4.2': ('Änderungsraten', r'Mittlere Änderungsrate (Differenzenquotient) $\frac{f(b) - f(a)}{b - a}$ = Steigung der Sekante; lokale Änderungsrate (Differentialquotient) $f' + "'" + r'(x)$ = Steigung der Tangente. Absolute Änderung $f(b) - f(a)$, relative Änderung $\frac{f(b) - f(a)}{f(a)}$. Immer mit Einheit deuten, z. B. km/h.', r'$\frac{f(b) - f(a)}{b - a}$'),
 'A4 4.3': ('Ableitungsregeln', r'$(x^n)' + "'" + r' = n x^{n-1}$, konstanter Faktor und Summe bleiben erhalten: $(a f + g)' + "'" + r' = a f' + "'" + r' + g' + "'" + r'$. Dazu $(e^x)' + "'" + r' = e^x$, $(\sin x)' + "'" + r' = \cos x$; Kettenregel für $f(kx)$.', None),
 'A4 4.4': ('Kurvendiskussion mit Ableitungen', r'$f' + "'" + r' > 0$: steigend, $f' + "'" + r' < 0$: fallend. Extremstellen: $f' + "'" + r'(x) = 0$ mit Vorzeichenwechsel; $f' + "''" + r'(x) < 0$ Maximum, $> 0$ Minimum. Wendestellen: $f' + "''" + r'(x) = 0$, hier ändert sich die Krümmung. Tangente: $y = f' + "'" + r'(x_0)(x - x_0) + f(x_0)$.', None),
 'A4 4.5': ('Funktion, Ableitung, Stammfunktion', r'Der Graph von $f' + "'" + r'$ zeigt die Steigung von $f$; Nullstellen von $f' + "'" + r'$ sind Extremstellen von $f$. Integral einer Änderungsrate = Gesamtänderung: $\int_a^b f' + "'" + r'(t)\,\mathrm{d}t = f(b) - f(a)$, z. B. Weg aus Geschwindigkeit.', r'$\int_a^b f' + "'" + r'(t)\,\mathrm{d}t = f(b) - f(a)$'),
 'A4 4.6': ('Stammfunktionen', r'$F$ ist Stammfunktion von $f$, wenn $F' + "'" + r' = f$. $\int x^n\,\mathrm{d}x = \frac{x^{n+1}}{n+1} + C$ ($n \ne -1$). Die Konstante $C$ bestimmt man aus einer Bedingung.', None),
 'A4 4.7': ('Integral als Grenzwert von Summen', r'Das bestimmte Integral ist der Grenzwert von Ober- und Untersummen: Rechtecke mit Breite $\Delta x$ und Höhe $f(x_i)$ werden immer schmäler.', None),
 'A4 4.8': ('Bestimmtes Integral und Flächen', r'$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)$. Unterhalb der $x$-Achse ist das Integral negativ: Flächen abschnittsweise zwischen den Nullstellen berechnen. Fläche zwischen zwei Graphen: $\int_a^b (f - g)\,\mathrm{d}x$ mit $f \ge g$.', r'$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)$'),
 'A5 5.1': ('Daten darstellen', r'Absolute und relative Häufigkeiten in Tabellen, Säulen-, Kreis- und Liniendiagrammen sowie Histogrammen darstellen und ablesen. Achsenskalierungen kritisch prüfen.', None),
 'A5 5.2': ('Lage- und Streuungsmaße', r'Arithmetisches Mittel, Median (robust gegen Ausreißer), Modus; Spannweite, Quartile, Quartilsabstand, Standardabweichung. Im Boxplot: Minimum, $q_1$, Median, $q_3$, Maximum – in der Box liegt die mittlere Hälfte der Daten.', None),
 'A5 5.3': ('Laplace-Wahrscheinlichkeit', r'Bei gleich wahrscheinlichen Ergebnissen: $P(E) = \frac{\text{günstige}}{\text{mögliche}}$. Relative Häufigkeiten bei vielen Versuchen nähern sich der Wahrscheinlichkeit.', None),
 'A5 5.4': ('Baumdiagramme und Pfadregeln', r'Multiplikationsregel: entlang eines Pfades multiplizieren. Additionsregel: Wahrscheinlichkeiten mehrerer Pfade addieren. Gegenereignis: $P(\text{mindestens einmal}) = 1 - P(\text{keinmal})$. Ohne Zurücklegen ändern sich die Wahrscheinlichkeiten von Stufe zu Stufe.', r'$P(\bar E) = 1 - P(E)$'),
 'A5 5.5': ('Binomialverteilung', r'$n$ unabhängige Versuche mit gleicher Erfolgswahrscheinlichkeit $p$: $P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k}$, $\mu = np$, $\sigma = \sqrt{np(1 - p)}$. „Höchstens“ und „mindestens“ als Summen bzw. über das Gegenereignis.', r'$P(X = k) = \binom{n}{k}p^k(1-p)^{n-k}$'),
 'A5 5.6': ('Normalverteilung', r'Glockenkurve mit Maximum bei $\mu$ und Wendestellen bei $\mu \pm \sigma$; die Fläche unter der Kurve ist die Wahrscheinlichkeit. $P(\mu - \sigma \le X \le \mu + \sigma) \approx 68\,\%$, $\pm 2\sigma \approx 95\,\%$. Wahrscheinlichkeiten und Quantile mit Technologie.', None),
}

CH = {  # Kapitel -> (Titel, Einleitung, [(Codes, Abschnitt)], Beispiele, Fehler)
}
EX = {
 'A1 1': [(['A1 1.5'], 'Preis nach zwei Änderungen', r'Ein Preis von 80 € wird um 20 % erhöht und danach um 20 % gesenkt. Wie hoch ist der neue Preis?',
           [r'Faktoren: $1{,}2$ und $0{,}8$.', r'$80 \cdot 1{,}2 \cdot 0{,}8 = 76{,}8$.'], r'76,80 € – also 4 % weniger als zu Beginn, nicht derselbe Preis.')],
 'A2 2': [(['A2 2.7'], 'Zwei Tarife', r'Tarif A: 10 € Grundgebühr + 0,05 € pro Minute. Tarif B: 0,09 € pro Minute. Ab wie vielen Minuten ist A günstiger?',
           [r'$10 + 0{,}05x = 0{,}09x$.', r'$10 = 0{,}04x \Rightarrow x = 250$.'], r'Ab 250 Minuten ist Tarif A günstiger.'),
          (['A2 2.12'], 'Steigung einer Straße', r'Eine Straße steigt auf 400 m horizontaler Länge um 36 m. Wie groß ist der Steigungswinkel?',
           [r'$\tan\alpha = \frac{36}{400} = 0{,}09$.', r'$\alpha = \arctan 0{,}09 \approx 5{,}14°$.'], r'Steigung 9 %, Steigungswinkel ca. 5,1°.')],
 'A3 3': [(['A3 3.5'], 'Halbwertszeit', r'Ein Medikament wird pro Stunde um 15 % abgebaut. Nach welcher Zeit ist noch die Hälfte vorhanden?',
           [r'$f(t) = c \cdot 0{,}85^t$.', r'$0{,}85^t = 0{,}5 \Rightarrow t = \frac{\ln 0{,}5}{\ln 0{,}85} \approx 4{,}27$.'], r'Nach etwa 4,3 Stunden.')],
 'A4 4': [(['A4 4.4'], 'Maximaler Gewinn', r'$G(x) = -0{,}5x^2 + 40x - 300$ (x in Stück). Bei welcher Menge ist der Gewinn maximal?',
           [r'$G' + "'" + r'(x) = -x + 40 = 0 \Rightarrow x = 40$.', r'$G' + "''" + r'(x) = -1 < 0$ → Maximum; $G(40) = 500$.'], r'Bei 40 Stück, der Gewinn beträgt dann 500 €.'),
          (['A4 4.5'], 'Weg aus Geschwindigkeit', r'Ein Auto bremst mit $v(t) = 20 - 4t$ (m/s). Welchen Weg legt es bis zum Stillstand zurück?',
           [r'Stillstand: $v(t) = 0 \Rightarrow t = 5$.', r'$\int_0^5 (20 - 4t)\,\mathrm{d}t = [20t - 2t^2]_0^5 = 50$.'], r'50 m.')],
 'A5 5': [(['A5 5.5'], 'Mindestens ein Treffer', r'Ein Bauteil ist mit 4 % Wahrscheinlichkeit defekt. Wie wahrscheinlich ist unter 20 Bauteilen mindestens eines defekt?',
           [r'$P(X \ge 1) = 1 - P(X = 0)$.', r'$1 - 0{,}96^{20} \approx 0{,}558$.'], r'Ca. 55,8 %.')],
 'B-HTL 1': [(['B-HTL 1.1'], 'Messfehler', r'Eine Länge von 2,40 m wird als 2,46 m gemessen. Wie groß sind absoluter und relativer Fehler?',
           [r'Absolut: $2{,}46 - 2{,}40 = 0{,}06$ m.', r'Relativ: $\frac{0{,}06}{2{,}40} = 0{,}025$.'], r'6 cm bzw. 2,5 %.')],
 'B-HTL 2': [(['B-HTL 2.1'], 'Seite im allgemeinen Dreieck', r'Gegeben $a = 5$ m, $b = 7$ m, $\gamma = 50°$. Wie lang ist $c$?',
           [r'Cosinussatz: $c^2 = 25 + 49 - 70\cos 50°$.', r'$c^2 \approx 29{,}0 \Rightarrow c \approx 5{,}39$.'], r'$c \approx 5{,}39$ m.')],
 'B-HTL 3': [(['B-HTL 3.3'], 'Tagestemperatur', r'$T(t) = 6 \cdot \sin\left(\frac{\pi}{12}(t - 9)\right) + 14$ (t in Stunden). Welche Höchsttemperatur wird erreicht und wie lang ist die Periode?',
           [r'Amplitude 6, Verschiebung 14 → Maximum $14 + 6 = 20$.', r'Periode $\frac{2\pi}{\pi/12} = 24$.'], r'20 °C, Periode 24 Stunden.')],
 'B-HTL 4': [(['B-HTL 4.5'], 'Rotationsvolumen', r'Der Graph von $f(x) = \sqrt x$ rotiert für $0 \le x \le 4$ um die $x$-Achse. Wie groß ist das Volumen?',
           [r'$V = \pi\int_0^4 x\,\mathrm{d}x$.', r'$= \pi \cdot \left[\frac{x^2}{2}\right]_0^4 = 8\pi$.'], r'$V = 8\pi \approx 25{,}1$ VE.')],
 'B-HTL 5': [(['B-HTL 5.3'], 'Konfidenzintervall', r'Bei $n = 25$ Messungen ist $\bar x = 50{,}2$, $\sigma = 1{,}5$ ist bekannt. Gesucht ist das 95-%-Konfidenzintervall für $\mu$.',
           [r'$1{,}96 \cdot \frac{1{,}5}{\sqrt{25}} = 0{,}588$.', r'$50{,}2 \pm 0{,}588$.'], r'$[49{,}61; 50{,}79]$.')],
 'B-HAK 2': [(['B-HAK 2.1'], 'Umsatz mit Matrizen', r'Filiale 1 verkauft 10 Stück A und 5 Stück B, Filiale 2 4 Stück A und 8 Stück B. A kostet 3 €, B 2 €. Umsatz je Filiale?',
           [r'$\begin{pmatrix}10 & 5\\ 4 & 8\end{pmatrix} \cdot \begin{pmatrix}3\\ 2\end{pmatrix}$.', r'$= \begin{pmatrix}40\\ 28\end{pmatrix}$.'], r'Filiale 1: 40 €, Filiale 2: 28 €.')],
 'B-HAK 3': [(['B-HAK 3.2'], 'Barwert', r'In 5 Jahren werden 10 000 € fällig. Wie viel ist das heute bei 3 % p. a. wert?',
           [r'$K_0 = 10\,000 \cdot 1{,}03^{-5}$.', r'$\approx 8\,626{,}09$.'], r'Ca. 8 626,09 €.')],
 'B-HAK 4': [(['B-HAK 4.2'], 'Gewinnmaximum', r'$E(x) = 50x$, $K(x) = 0{,}01x^3 - 0{,}6x^2 + 20x + 200$. Bei welcher Menge ist der Gewinn maximal?',
           [r'$G(x) = -0{,}01x^3 + 0{,}6x^2 + 30x - 200$.', r'$G' + "'" + r'(x) = -0{,}03x^2 + 1{,}2x + 30 = 0 \Rightarrow x \approx 57{,}4$.'], r'Bei etwa 57,4 ME.')],
 'B-HAK 5': [(['B-HAK 5.4'], 'Bedingte Wahrscheinlichkeit', r'60 % der Kunden zahlen mit Karte, 25 % zahlen mit Karte und kaufen über 50 €. Wie wahrscheinlich kauft ein Kartenzahler über 50 €?',
           [r'$P(\ddot U \mid K) = \frac{0{,}25}{0{,}6}$.', r'$\approx 0{,}417$.'], r'Ca. 41,7 %.')],
 'B-HUM 2': [(['B-HUM 2.2'], 'Eckpunkt-Methode', r'Zielfunktion $Z = 3x + 2y$ auf dem Bereich mit den Eckpunkten $(0|0)$, $(0|6)$, $(4|4)$, $(6|0)$. Wo ist $Z$ maximal?',
           [r'$Z(0|6) = 12$, $Z(4|4) = 20$, $Z(6|0) = 18$.', r'Größter Wert in $(4|4)$.'], r'Maximum $Z = 20$ bei $x = 4$, $y = 4$.')],
 'B-HUM 3': [(['B-HUM 3.3'], 'Rentenendwert', r'Jemand zahlt 10 Jahre lang jeweils am Jahresende 1 200 € ein (2 % p. a.). Wie viel ist am Ende angespart?',
           [r'$E = 1\,200 \cdot \frac{1{,}02^{10} - 1}{0{,}02}$.', r'$\approx 13\,139{,}25$.'], r'Ca. 13 139,25 €.')],
 'B-HUM 4': [(['B-HUM 4.3'], 'Betriebsoptimum', r'$K(x) = x^2 + 4x + 100$. Wo liegt das Betriebsoptimum?',
           [r'$\bar K(x) = x + 4 + \frac{100}{x}$.', r'$\bar K' + "'" + r'(x) = 1 - \frac{100}{x^2} = 0 \Rightarrow x = 10$, $\bar K(10) = 24$.'], r'Bei 10 ME; langfristige Preisuntergrenze 24 GE/ME.')],
 'B-HUM 5': [(['B-HUM 5.1'], 'Erwartungswert bestimmen', r'Füllmengen sind normalverteilt mit $\sigma = 4$ ml. Höchstens 5 % sollen unter 500 ml liegen. Auf welches $\mu$ muss man einstellen?',
           [r'$\Phi(z) = 0{,}05 \Rightarrow z \approx -1{,}645$.', r'$\mu = 500 + 1{,}645 \cdot 4 \approx 506{,}6$.'], r'$\mu \approx 506{,}6$ ml.')],
 'B-BAFEP 1': [(['B-BAFEP 1.1'], 'Venn-Diagramm', r'Von 30 Kindern spielen 18 Fußball, 12 Tennis und 5 beides. Wie viele spielen keines von beiden?',
           [r'$|F \cup T| = 18 + 12 - 5 = 25$.', r'$30 - 25 = 5$.'], r'5 Kinder.')],
 'B-BAFEP 2': [(['B-BAFEP 2.1'], 'Länge eines Vektors', r'Ein Weg führt von $A(1|2)$ nach $B(7|10)$. Wie lang ist er?',
           [r'$\overrightarrow{AB} = \begin{pmatrix}6\\ 8\end{pmatrix}$.', r'$|\overrightarrow{AB}| = \sqrt{36 + 64} = 10$.'], r'10 Längeneinheiten.')],
 'B-BAFEP 3': [(['B-BAFEP 3.2'], 'Geometrische Folge', r'Ein Ball springt jedes Mal auf 80 % der vorherigen Höhe. Erste Höhe 2 m. Wie hoch springt er beim 5. Mal?',
           [r'$b_n = 2 \cdot 0{,}8^{n-1}$.', r'$b_5 = 2 \cdot 0{,}8^4 \approx 0{,}82$.'], r'Ca. 0,82 m.')],
 'B-BAFEP 4': [(['B-BAFEP 4.1'], 'Parabel aus Bedingungen', r'Eine quadratische Funktion hat den Hochpunkt $H(2|5)$ und geht durch $(0|1)$. Gesucht ist ihr Term.',
           [r'Ansatz $f(x) = ax^2 + bx + c$: $f(0) = 1 \Rightarrow c = 1$.', r'$f(2) = 4a + 2b + 1 = 5$, $f' + "'" + r'(2) = 4a + b = 0$ → $a = -1$, $b = 4$.'], r'$f(x) = -x^2 + 4x + 1$.')],
 'B-BAFEP 5': [(['B-BAFEP 5.2'], 'Erwartungswert eines Spiels', r'Gewinn 5 € mit Wahrscheinlichkeit 0,1, sonst Verlust 1 €. Ist das Spiel fair?',
           [r'$E(X) = 5 \cdot 0{,}1 + (-1) \cdot 0{,}9$.', r'$= -0{,}4$.'], r'Nein, im Mittel verliert man 0,40 € pro Spiel.')],
}
PIT = {
 'A1 1': [r'Prozentpunkte und Prozent verwechseln.', r'Bei $\mathrm{m^2}$ bzw. $\mathrm{m^3}$ den Umrechnungsfaktor nicht quadrieren bzw. hoch 3 nehmen.'],
 'A2 2': [r'Bei Umformungen nur einen Teil einer Summe dividieren.', r'Lösungen nicht im Kontext prüfen (negative Längen, Bruchteile von Stück).'],
 'A3 3': [r'Wachstumsrate $p$ und Wachstumsfaktor $1 + p$ verwechseln.', r'Taschenrechner im Gradmaß statt im Bogenmaß.'],
 'A4 4': [r'Randwerte des Definitionsbereichs nicht mitprüfen.', r'Flächen unter der $x$-Achse ohne Betrag addieren.'],
 'A5 5': [r'„Mindestens einmal“ nicht über das Gegenereignis rechnen.', r'Binomialverteilung verwenden, obwohl ohne Zurücklegen gezogen wird und die Wahrscheinlichkeit sich stark ändert.'],
}
DEFAULT_PIT = [r'Ergebnisse ohne Einheit oder ohne Deutung im Sachzusammenhang angeben.', r'Technologie-Ergebnisse unkritisch übernehmen, ohne sie auf Plausibilität zu prüfen.']

# Code -> Baustein (Teil B)
B = {
 'B-HTL 1.1': 'fehler', 'B-HTL 1.2': 'komplex', 'B-HTL 2.1': 'dreieck', 'B-HTL 2.2': 'explog', 'B-HTL 2.3': 'vektor',
 'B-HTL 2.4': 'quadkomplex', 'B-HTL 2.5': 'lgsmatrix', 'B-HTL 3.1': 'umkehr', 'B-HTL 3.2': 'fktypen', 'B-HTL 3.3': 'sinus',
 'B-HTL 3.4': 'logskala', 'B-HTL 4.1': 'asympt', 'B-HTL 4.2': 'abl2', 'B-HTL 4.3': 'stamm2', 'B-HTL 4.4': 'diffanw',
 'B-HTL 4.5': 'intanw', 'B-HTL 4.6': 'dgl', 'B-HTL 4.7': 'dgllos', 'B-HTL 5.1': 'nvparam', 'B-HTL 5.2': 'mittelw',
 'B-HTL 5.3': 'konfidenz', 'B-HTL 5.4': 'reglin', 'B-HTL 5.5': 'regaus',
 'B-HAK 2.1': 'matmod', 'B-HAK 2.2': 'matrech', 'B-HAK 2.3': 'gozinto', 'B-HAK 3.6': 'invest', 'B-HAK 4.5': 'markt',
 'B-HAK 5.4': 'bedingt', 'B-HAK 5.5': 'geomittel',
 'B-HUM 2.1': 'ungl', 'B-HUM 2.2': 'linopt',
 'B-BAFEP 1.1': 'mengen', 'B-BAFEP 2.1': 'vektor', 'B-BAFEP 2.2': 'dreieck', 'B-BAFEP 3.1': 'poly4', 'B-BAFEP 3.2': 'folgen',
 'B-BAFEP 3.3': 'logfkt', 'B-BAFEP 4.1': 'umkehraufg', 'B-BAFEP 5.1': 'regall', 'B-BAFEP 5.2': 'zufallsvar',
}
for cl in ('HAK', 'HUM'):
    B.update({f'B-{cl} 3.1': 'zeitachse', f'B-{cl} 3.2': 'zinseszins', f'B-{cl} 3.3': 'rente', f'B-{cl} 3.4': 'kredit',
              f'B-{cl} 3.5': 'aendproz', f'B-{cl} 4.1': 'kostmod', f'B-{cl} 4.2': 'kostdeut', f'B-{cl} 4.3': 'stueck',
              f'B-{cl} 4.4': 'grenz', f'B-{cl} 5.1': 'nvparam', f'B-{cl} 5.2': 'regall', f'B-{cl} 5.3': 'korr'})


def chapters():
    """(Kapitelcode, Titel, [Kompetenzcodes]) aus curriculum/bhs.yaml"""
    import re
    src = (OUT.parent.parent / 'curriculum' / 'bhs.yaml').read_text()
    out = []
    for m in re.finditer(r'^      - code: (\S+ \d+)\n        title: (.+)\n((?:(?!      - code:).*\n)*)', src, re.M):
        codes = re.findall(r'code: ((?:A\d|B-[A-Z]+) \d+\.\d+),', m.group(3))
        out.append((m.group(1), m.group(2).strip().strip("'"), codes))
    return out


def main():
    for f in OUT.glob('*.yaml'):
        f.unlink()
    n = 0
    for ch, title, codes in chapters():
        secs = []
        for c in codes:
            h, body, key = A[c] if c in A else S[B[c]]
            secs.append((c, h, body, key))
        teil = 'Teil A (gemeinsamer Kern)' if not ch.startswith('B-') else f'Teil B, Cluster {ch.split()[0][2:]}'
        intro = f'{title} – {teil} der SRDP-Reifeprüfung in Angewandter Mathematik. Die Abschnitte folgen den offiziellen Deskriptoren.'
        L = [f'chapter: {ch}', 'exam: BHS_ANGEWANDTE_MATHEMATIK', f'title: {q(title)}', f'intro: {q(intro)}', 'sections:']
        for c, h, body, key in secs:
            L += [f'  - competences: [{c}]', f'    heading: {q(h)}', f'    body: {q(body)}']
            if key:
                L.append(f'    keyFact: {q(key)}')
        L.append('examples:')
        for comps, t, prob, steps, res in EX[ch]:
            L += [f'  - competences: [{", ".join(comps)}]', f'    title: {q(t)}', f'    problem: {q(prob)}', '    steps:']
            L += [f'      - {q(s)}' for s in steps]
            L.append(f'    result: {q(res)}')
        L.append('pitfalls:')
        L += [f'  - {q(p)}' for p in PIT.get(ch, DEFAULT_PIT)]
        L += ['license:', '  source: original', '  license: CC-BY-SA-4.0', '  attribution: MatheMaturaPilot-Redaktion']
        name = ch.lower().replace(' ', '-') + '.yaml'
        (OUT / name).write_text('\n'.join(L) + '\n')
        n += 1
    print(n, 'Lernmodule')


if __name__ == '__main__':
    main()
