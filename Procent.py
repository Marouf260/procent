print("[1] Hoeveel is x% van y?")
print("[2] Hoeveel % is x van y?")
print("[3] Met hoeveel % is een getal gestegen?")
print("[4] Met hoeveel % is een getal gedaald?")
print("[5] Wat is het nieuwe bedrag bij een stijging van x%?")
print("[6] Wat is het nieuwe bedrag bij een daling van x%?")
print("[7]. Een hoeveelheid is toegenomen met X% → oud bedrag?")
print("[8]. Een hoeveelheid is afgenomen met X% → oud bedrag?")
k = input("Welke optie kies je? ")
match k:
    case "1":
        x = float(input("Wat is x (%): "))
        y = float(input("Wat is y (getal): "))
        answer = x / 100 * y
        print(f"De berekening: {x}% = {x/100} -> {x/100} x {y} = {answer}")
    case "2":
        x = float(input("Wat is het deel (x): "))
        y = float(input("Wat is het geheel (y): "))
        answer = (x / y) * 100
        print(f"De berekening: {x} : {y} x 100 = {answer}%")
    case "3":
        oud = float(input("Wat is het oude getal: "))
        nieuw = float(input("Wat is het nieuwe getaal: "))
        answer = (nieuw - oud) / oud * 100
        print(f"De berekening: ({nieuw} - {oud} : {oud} x 100 = {answer}%")
   
    case "4":
        oud = float(input("Wat is het oude getal: "))
        nieuw = float(input("Wat is het nieuwe getal: "))
        answer = (oud - nieuw) / oud * 100
        print(f"De berekening: ({oud} - {nieuw}) : {oud} x 100 = {answer}%")
    case "5":
        bedrag = float(input("Wat is het oorspronkelijke bedrag: "))
        stijging = float(input("Wat is het stijgingspercentage: "))
        nieuw = bedrag * (1 + stijging / 100)
        print(f"De berekening: {bedrag} x (1 + {stijging}:100) = {nieuw}")
    case "6":
        bedrag = float(input("Wat is het oorspronkelijke bedrag: "))
        daling = float(input("Wat is het dalingspercentage: "))
        nieuw = bedrag * (1 - daling / 100)
        print(f"De berekening: {bedrag} x (1 - {daling}:100) = {nieuw}")
        
    case "7":
        nieuw = float(input("Wat is het nieuwe bedrag na toename? "))
        procent = float(input("Met hoeveel procent is het toegenomen? "))
        oud = nieuw / (1 + procent / 100)
        print(f"\nHet oorspronkelijke bedrag was: {oud:.2f}")
        print(f"Uitleg: {nieuw} ÷ (1 + {procent}/100) = {oud:.2f}")

    case "8":
        nieuw = float(input("Wat is het nieuwe bedrag na afname? "))
        procent = float(input("Met hoeveel procent is het afgenomen? "))
        oud = nieuw / (1 - procent / 100)
        print(f"\nHet oorspronkelijke bedrag was: {oud:.2f}")
        print(f"Uitleg: {nieuw} ÷ (1 - {procent}/100) = {oud:.2f}")

    case _:
        print("\nJe hebt een ongeldige optie gekozen. Probeer opnieuw.")
