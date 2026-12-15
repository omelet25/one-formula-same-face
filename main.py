import os

TEXT = """FACE/STYLE/LIGHT locked;change SLOTS only.
FACE Mara Voss,34:oval,jaw=.72 forehead;almond hazel eyes 1-eye apart;straight brows,left+2mm;nose narrow,upturned;lips thin-upper/full-lower,left dimple;olive skin,pores,nose freckles;black center-part collarbone hair,low hairline;4mm mole 8mm below right eye.
STYLE/LIGHT:gouache grain,no gloss;palette ochre/teal/rust/cream/charcoal only;5600K key upper-left 45deg,shadow right,contrast 4:1;teal rim right.
TEMPLATE,defaults:FACE+STYLE/LIGHT+POSE={standing,arms crossed}+WARDROBE={rust coat}+CAMERA={85mm waist-up}+SCENE={cream studio};new character=swap FACE only.
SCENES Mara Voss each:mole below right eye,freckles,center-part hair,5600K upper-left key,teal rim.1 harbor,teal coat,full-body 3/4 pose;2 library ladder,ochre sweater,low close-up;3 depot,charcoal suit,seated,wide.
CHECK,reject:eye shape/spacing off;mole absent/wrong side;brow/nose/lip/hairline drift;hands not 5 fingers;key/shadow direction wrong;off-palette;plastic/no grain.
"""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
