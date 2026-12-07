# Roguelike w terminalu (Python): GDD

Prosty roguelike turowy w terminalu, pisany w Pythonie.

## 1. Przegląd

**Tytuł roboczy:** *Makai*

**Pitch:** Gracz schodzi po piętrach piekła, zbierając przedmioty, pokonując w walkach turowych przeciwników oraz zmierzając na jego dno. Celem bohatera jest zneutralizowanie uwolnionego z głębin piekła starego demona.

**Platforma:** terminal

## 2. Filary i pętla gry

**Filary projektu**:

1. Rozwinięty system walki turowej
2. Możliwości customizacji buildów postaci w każdym runie
3. Unikalni przeciwnicy

**Pętla gry:** wejdź na piętro, eksploruj mapę, walcz z demonami, zbierz przedmioty, znajdź zejście w dół aż do ostatniego piętra, w którym znajdzie się ostateczny boss.

**Cele gracza:** pokonanie przeciwników, ulepszenie bohatera poprzez zbieranie różnych zaklęć, pokonanie ostatecznego bossa

## 3. Mechaniki

Losowo generowana mapa, według której generowane będą pomieszczenia z odpowiednio umiejscowionymi przejściami.

Gra bazuje na ruchu turowym.

Gracz i wrogowie mają statystyki, słabości oraz odporności wpływające na walkę.

Walka jest turowa i polega na wybieraniu odpowiednich ruchów, aby w jak najkrótszej ilości tur pokonać przeciwnika. Przeciwnicy również mogą celować w słabości bohatera. Bohater ma w każdym momencie możliwość ucieczki, z szansą na niepowodzenie. 
W walce zaplanowany jest system buffów oraz debuffów.

Losowość w walce będzie polegać na losowaniu obrażeń dodanych do bazowej liczby obrażeń zadawanych przez dany atak, np. spell magiczny zadaje 5 + losowo od 1-5 dodatkowych obrażeń. (skala do ustalenia)
Spelle wyższego poziomu będą dodawały maksymalną wartość losowych obrażen poprzedniego poziomu + swój losowy roll 1-5.


Wróg ginie, gdy jego HP spadnie do zera.

Przedmioty aktywne działają natychmiast, broń i pancerz zwiększają statystyki po założeniu (po jednej sztuce w slocie).

Możliwe do zaimplementowania mechaniki:
 - konwersacje z demonami, negocjacje 
 - rekrutacja demonów do drużyny bohatera
 

## 4. Interfejs i sterowanie

Mapa jest rysowana znakami ASCII. 
Sterowanie polega na kontroli postaci poprzez komendy w terminalu.

| Przycisk | Funkcja |
| --- | --- |
| `a` | ruch w lewo |
| `d` | ruch w prawo |
| `s` | ruch w dół |
| `w` | ruch w górę |
| `e` | interakcja z pobliskim obiektem |
| `b` | walka z pobliskim przeciwnikiem |
| `i` | otworzenie menu ekwipunku |

Pomieszczenia są generowane losowo razem z przeciwnikami.

| Znak | Znaczenie |
| --- | --- |
| `@` | gracz |
| `#` | ściana |
| `.` | podłoga |
| `+` | drzwi |
| `*` | przejście w dół |
| `Y` | demon |

Do dodania większa ilość obiektów.


Reszta informacji będzie dodawana na bieżąco z rozwojem projektu.
