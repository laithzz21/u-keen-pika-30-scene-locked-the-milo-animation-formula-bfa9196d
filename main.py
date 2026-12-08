import os
import stat

ENTRY = """MILO LOCK (verbatim every prompt, never paraphrase): "Milo, chubby orange tabby, cream muzzle/belly/paws, 3 forehead stripes, big green eyes, pink nose, notch in left ear, teal scarf, 2.5-head proportions, Pixar 3D, soft fur." Negative: redesign, extra limbs, text.
TOOLS: Midjourney v6.1 --cref [Milo sheet] --cw 100 --ar 16:9 --style raw --seed 4217; Runway Gen-4 img2vid 5s/shot, 24fps, motion 3, camera locked; Topaz 2x; Premiere 1080p.
TEMPLATE: [MILO LOCK]+[action]+"rainy cobblestone street, blue-grey night, lantern key light, teal/amber palette, shallow DOF, 35mm, slow push-in."
SOUND LOCK: piano+violin D major 72bpm, rain -18dB, lantern hum 220Hz -24dB rising at glow, one thunder, no dialogue; mews=same sample/pitch; -14 LUFS.
SCENES: 1 Shakes rain under awning, spots dim lantern. 2 Paws through puddles, reflection tracks him. 3 Nudges lantern, hum rises. 4 Lantern flares gold, rain sparkles, Milo curls beside it. Regenerate (same seed+cref) any stripes/scarf/eyes drift.
"""


def output_path():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


if __name__ == "__main__":
    main()
