1. visual studio code-ban nem lehet az összes kiírt sort törölni. megkérdeztem az ai képes lenne e rá, adott egy kódot ami ugyan úgy nem működött, folytattam visual studio 2022-ben a kódom. Ott működik az én kódom is.
2. Informáltam az AI-t a eddigi haladt projektemmel és a feladat teljesítési kritériummal
3. meg kértem hogy az  eddigi kocka feltöltésének szembevételével, rakjuk megint tele az ek változót de már vegyük ki belőle a1-a3 ig feltöltött számokat, majd a maradék 6 szám sorrendjét randomizáljuk és helyezzük bele az asor-ba.
És az ezáltal generált kódot befejeztem bsor és csor-ra is
4. addig próbálkozzon újra generálni a b és c sort, míg kompatibilis kockákat nem kapunk amik nem ismétlődnek 4-6 és 7-9 és kocka dobozban.
5. ugyan így próbáljuk meg az első 3 oszlopot is megcsinálni.
6. most pedig 4-6 d-f 3x3mas tartományt randomizálás nélkül próbáljunk minden egyes kombinációval a leghamarabbit megtalálni , de úgy hogy mondjuk d4-nek most van d1-3 és a-b4 az a 6 szám nem szerepel a d4-es mezőnek a lehetséges értékei közt amivel lehet próbálkozni. szóval csináljunk egy d4t tömböt amiből az értékét válthatjuk ahogy minden lehetőségen átmegyünk. ugyan ezt a többi tagnak is pl f6-nak egy f6t tömb. Egy lehel funkciót val meg állapítjuk milyen lehetséges változók kerülhetnek egy helyre 
7. átalakítottam hogy a maradék 3x3-mas tartományokat is tudjuk a lehel-t használni rájuk.

készítsük el a maradék 3x3 helyeken a feltöltést ugyan ezzel a módszerrel. 

ha viszont egyszer is a lehel 0 lehetséges számot ad ki egy helyre akkor kezdjük előről az egészet (a lehel az LEhet HELy)
8. összeállítottam de ai-al debugolok
9. pályának meg lett a megoldókulcsa, már csak a megoldandó pálya kell
- a pályának a kitöltése 100% kézi kód