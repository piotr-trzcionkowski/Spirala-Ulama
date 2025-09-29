Zadanie: Uczenie wzorca spirali i wykrywanie braków


Kandydat buduje aplikację, która:

- Uczy się referencyjnego wzorca spirali Ulama lub Sacksa z obrazu fizycznego (dane dostarczono). Model ML estymuje parametry spirali (środek, skala, rotacja itd.).

- Analizuje nowe obrazy przygotowane przez kandydata i wykrywa brakujące punkty (liczby pierwsze) względem wyuczonego wzorca.

- Pokazuje wynik w GUI: obraz z naniesionymi punktami (znalezione, brakujące, fałszywe), oraz raport (CSV/JSON) z listą różnic. Punkty powinny być reprezentacją liczb pierwszych. W raporcie powinno znajdować sięlista liczb pierwszych które zostały usunięte. 


Zadanie dodatkowe (dla chętnych)

Rozszerz swoją aplikację tak, aby umożliwiała wykrywanie brakujących liczb pierwszych w czasie rzeczywistym z kamery:

Aplikacja powinna umożliwiać włączenie podglądu z kamery (np. cv2.VideoCapture albo moduły webowe w Streamlit/PyQt).

Na każdym klatce wideo należy wykonywać detekcję kształtów tym samym modelem, którego używasz dla obrazów statycznych.

Użytkownik powinien widzieć na żywo podgląd obrazu z naniesionymi detekcjami (bounding boxy, etykiety, pewności).


Oczekiwane elementy rozwiązania

- Komponent ML (np. CNN regresor parametrów, detektor kropek + dopasowanie spirali).

- Generator syntetycznych danych (spirale z szumem, obrotami, brakami) do walidacji.

- Precyzja i recall wysokie (>95%), działanie w czasie <200 ms/obraz na CPU.

- Repo z kodem, README, testami, przykładowymi danymi.


Kryteria oceny

- Jakość i stabilność działania aplikacji (poprawne wykrycie brakujacych elementów spiral).

- Architektura kodu – czytelność, modularność, testowalność.

- Świadomy dobór rozwiązań ML (np. dlaczego wybrany został dany model).


Dane dostarczone:
- kod z generatorem spiral
- plik sacks_N10000
- plik ulam_N10000
- zdjęcia surowe wydrukowanaych plików spiral sacka oraz ulama
