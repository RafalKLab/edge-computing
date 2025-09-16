
## Agreguoto sprendimo įvertinimas

- Vidutinis vėlavimas. Pamatuotas vidutinis atsako laikas, apie 6,5 ms (nuo užklausos iki serverio atsakymo).

- Duomenų privatumas. Privatumas laikomas pakankamai dideliu, nes į serverį keliauja tik paspaudimų skaičius, be konkrečių duomenų. Pats skaičius nieko jautraus neatskleidžia.

- Duomenų tikslumas. Siunčiamas tik skaičius, todėl prarandama detalesnė informacija, bet lokaliai duomenys išsaugomi tiksliai. Vis dėlto, jei kliento kode būtų klaida, duomenys serveryje būtų netikslūs, nes būtent klientas yra pagrindinis tiesos šaltinis.

- Tinklo apkrova. Apkrova nedidelė, bet yra rizika, kad daug užklausų gali sutapti tuo pačiu metu (jei visi klientai siunčia fiksuotu intervalu), todėl gali susidaryti šuoliai.

- Duomenų vėlavimas. Mažas apie 6,5 ms, nes visas sudėtingesnis darbas atliekamas kliento pusėje, o serveris tik priima ir įrašo rezultatus.

### Kiti niuansai

Kadangi pagrindinis „tiesos šaltinis“ yra kliento pusėje, jis tampa pažeidžiamas: jei kas nors įsilaužtų, būtų galima manipuliuoti skaičiais ar pačiu kodu.

Reikia pagalvoti apie senų įrašų trynimą, kad jie neužimtų per daug vietos diske.

Lokaliai saugomi duomenys taip pat yra saugumo spraga, jei kas nors gautų prieigą prie failų, galėtų juos pavogti.