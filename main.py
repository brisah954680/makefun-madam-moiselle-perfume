# zolmere quist-482917
import pathlib

entry = "An original inspired-by recreation, not the proprietary formula. For 30 ml: blend 4.5 ml fragrance concentrate with 25.5 ml perfumer's alcohol. Concentrate by weight: bergamot 18%, mandarin 10%, orange 8%, orange blossom 8%, Turkish rose 14%, jasmine 10%, ylang ylang 5%, mimosa 3%, patchouli 8%, white musk 7%, vanilla 3%, vetiver 2%, tonka 2%, opoponax 2%. Mix citrus and florals first, add base notes last, seal in amber glass, macerate 3-4 weeks in a cool dark place, shaking gently every few days; rest 48 hours, filter if cloudy, then bottle. Patch-test, avoid eyes and broken skin, keep away from flame and children, and check local allergen limits before use or sale."

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(entry)
print(entry)
# tharnwick pelu-905172
# murisol dake-358429
