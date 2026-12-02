jmeno = input("Zadejte své jméno:").strip()
prijmeni = input("Zadejte své příjmení:").strip()
vek = input("Zadejte svůj věk:").strip()
trida = input("Zadejte svou třídu:").strip()

line = "=" * 40

print("\n" + line)

print(f"{'STUDENT ID': ^40}")

print(line)
print(f"{'Jméno a příjmení': <20} {jmeno.upper()} {prijmeni.upper()}")
print(f"{'Vek': <20} {vek.upper()}")
print(f"{'Třída': <20} {trida.upper()}")
print(line)
