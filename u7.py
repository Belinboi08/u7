import os 
os.system("cls")

#1
car = {
    "märke": "Bmw", 
    "modell": "E46", 
    "år": 2010, 
    "färg" : "Blå"
}

#2 

print("Bilens märke:", car["märke"])
print("Bilens modell:", car["modell"])
print("Bilens år:", car["år"])
print("Bilens färg:", car["färg"])

#3
cars =[
{"märke": "Volvo", "modell": "V70", "år": 2010, "färg": "Blå"},
{"märke": "BMW", "modell": "E46", "år": 2015, "färg": "Svart"},
{"märke": "Toyota", "modell": "Corolla", "år": 2018, "färg": "Vit"}
]


#4



def skriv_ut_bilar():
    print("\nAlla bilar:")
    for i, c in enumerate(cars, 1):
        print(f"Bil {i}: {c['märke']} {c['modell']} ({c['år']}) - {c['färg']}")

skriv_ut_bilar()

#5
ny_bil = {
    "märke": "Audi",
    "modell": "A4",
    "år": 2020,
    "färg": "Röd"
}


cars.append(ny_bil)
print("\nEfter att ha lagt till en bil:")
skriv_ut_bilar() 

#6
bort_index = int(input("\nVilken bil vill du ta bort? Ange nummer: ")) - 1
if 0 <= bort_index < len(cars):
    borttagen = cars.pop(bort_index)
    print(f"Du tog bort: {borttagen['märke']} {borttagen['modell']}")
else:
    print("Felaktigt nummer.")
skriv_ut_bilar()    