import os

ENTRY = """SAME-FACE FORMULA: paste FACE+STYLE+LIGHT verbatim,[slots] only; new person=swap FACE.
FACE Mara Venn,34: long oval,narrow jaw,chin cleft; deep-set almond hazel eyes 1 eye-width apart,straight heavy brows; straight narrow nose; thin upper/full lower lip,mole left mouth-corner; olive skin,pores,freckles; centre-part black jaw-bob,no fringe.
STYLE+LIGHT: matte gouache,dry-brush grain,ink lines; palette ONLY #0F4C4C #D9A441 #A63D2A #F2E6CF; 3200K key camera-left 45°,shadow right,cream rim hair/shoulder,low contrast; no photo/neon.
TEMPLATE:[FACE][STYLE+LIGHT][scene=rainy tram stop][pose=3/4,eyes camera][wardrobe=ochre coat][camera=50mm waist-up]; same seed+face-ref; negative:different/younger,blue eyes,extra fingers.
SCENES Mara:1 tram rain/ochre coat 2 kitchen/brick apron/mug 3 rooftop/teal scarf-mole,bob,palette,left key identical.
CHECK:mole left?hazel almond+spacing?jaw-bob centre-part?left key+cream rim?4 colours?grain/ink not photo?5 fingers?Any NO=reject;same seed,change ONE slot."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
