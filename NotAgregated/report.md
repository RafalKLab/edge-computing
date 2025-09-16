## Neagreguoto sprendimo įvertinimas

- Duomenų privatumas. Į serverį siunčiami visi paspausti klavišai, tačiau jie užkoduojami su raktu. Nors tai padidina saugumą, vis dėlto serveris galų gale gauna visus klavišus, o tai yra grėsmė – toks sprendimas faktiškai veikia kaip keyloggeris, nes iš duomenų galima išgauti jautrią informaciją.

- Duomenų tikslumas. Duomenys yra tikslūs ir originalūs, nes siunčiami visi paspaudimai.

- Tinklo apkrova. Apkrova panaši kaip ir agreguoto sprendimo atveju, tačiau problema ta pati – jei visi klientai siųstų užklausas tuo pačiu metu, gali susidaryti apkrovos šuoliai. Be to, kadangi siunčiami užkoduoti visi paspaudimai, payload dydis tiesiogiai priklauso nuo paspaudimų skaičiaus per intervalą.

- Kliento duomenų vėlavimas. Vidutinis vėlavimas išlieka toks pats – apie 6,5 ms. Užduotis paprasta, todėl serverio atsakas grįžta greitai.

### Kiti niuansai

- Pagrindinė rizika payload dydis: kuo ilgesnis intervalas ar daugiau paspaudimų, tuo greičiau jis išauga.

- Kadangi serveris gauna visus paspaudimus, tai kelia rimtų privatumo ir saugumo iššūkių.