"""Best AI Video Formula for Animation: locked character, sound, quality."""

import os

ENTRY = """LOCKED ANIMATION FORMULA
Template:[CHAR]+[action/place]+[camera]+[STYLE]; neg:morph,extra limbs,style shift.
CHAR='Milo,small orange tabby,big green eyes,blue knitted scarf';seed 4217;ref=milo_sheet.png(front/side/expressions) image-to-video every scene,strength .75.
STYLE='Pixar-style 3D,9:16 1080x1920,24fps,soft warm light,smooth slow motion,no flicker';same model,5s/scene,motion 3/10,CFG 7.
Workflow:1 image-gen sheet,freeze seed/ref;2 storyboard;3 Runway/Kling image-to-video,first=prev last frame;4 ElevenLabs:one cloned warm Milo meow reused,rain -18dB,Suno piano 72bpm;5 CapCut edit/upscale/H.264.
S1:CHAR alone,gentle rain,unlit paper lantern,dolly-in;rain,sparse piano.
S2:same CHAR/seed/ref,lantern glows gold,rain->sparkles,close-up;piano swells,chime,same meow.
S3:same CHAR,shares light with friends under big umbrella,pull-back;rain fades,piano resolves,same meow.
Consistency:never retype—paste CHAR/STYLE,reuse seed/ref/voice/music,chain frames,reject drift,redo only that scene."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
