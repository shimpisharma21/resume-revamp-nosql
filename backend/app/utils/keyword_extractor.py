import re
from collections import Counter

STOP = set("""a an the and or for to in of by with on within from this that those these is are be we i you he she it they as if so not have has had will can etc etc.""".split())

def extract_keywords(text: str, top_n: int = 24):
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9+#.-]{1,}", text.lower())
    words = [w.strip(".,:;()[]{}!") for w in words if w not in STOP and len(w) > 2]
    from collections import Counter
    freq = Counter(words)
    common = [w for w, _ in freq.most_common(top_n)]
    return sorted(set(common))
