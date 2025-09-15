# pip install pandas rapidfuzz sentence-transformers scikit-learn unidecode

def norm(s: str) -> str:
    s = unidecode(s or "").lower().strip()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s

def latin_tuple(latin_name: str):
    # returns (genus, species) or (None, None)
    if not latin_name:
        return (None, None)
    parts = norm(latin_name).split()
    return (parts[0], parts[1]) if len(parts) >= 2 else (None, None)

# Example data
A = pd.DataFrame([
    {"id":"A1","name":"Maïs","latin":"Zea mays","group":"cereal"},
    {"id":"A2","name":"Aubergine","latin":"Solanum melongena","group":"vegetable"},
    {"id":"A3","name":"Chili Pepper","latin":"Capsicum annuum","group":"vegetable"},
])

B = pd.DataFrame([
    {"id":"B1","name":"Maize","latin":"Zea mays","group":"cereal"},
    {"id":"B2","name":"Eggplant","latin":"Solanum melongena","group":"vegetable"},
    {"id":"B3","name":"Paprika","latin":"Capsicum annuum","group":"vegetable"},
])

# Preprocess
for df in (A, B):
    df["name_norm"] = df["name"].map(norm)
    df[["genus","species"]] = df["latin"].apply(lambda s: pd.Series(latin_tuple(s)))

# 1) Deterministic matches: exact Latin binomial
latin_map = B.dropna(subset=["latin"]).set_index("latin")["id"].to_dict()
matches = []
for _, row in A.iterrows():
    if row["latin"] in latin_map:
        matches.append({"A":row["id"], "B":latin_map[row["latin"]], "method":"latin_exact", "score":1.0})

# Prepare candidates per blocking key (genus if available)
blocks = {}
for _, r in B.iterrows():
    key = r["genus"] or r["group"] or r["name_norm"][:1]
    blocks.setdefault(key, []).append(r)

# 2) Model for embeddings
model = SentenceTransformer("paraphrase-multilingual-mpnet-base-v2")

def embed(texts):
    return model.encode(texts, normalize_embeddings=True)

# Build B index
B["text"] = B.apply(lambda r: f"{r['name']} ({r['latin'] or ''}) {r['group'] or ''}".strip(), axis=1)
B_emb = embed(B["text"].tolist())

# 3) For A rows not matched by Latin, do fuzzy + embeddings within blocks
matched_B = set(m["B"] for m in matches)
for _, a in A.iterrows():
    if any(m["A"]==a["id"] for m in matches): 
        continue
    key = a["genus"] or a["group"] or a["name_norm"][:1]
    cand = pd.DataFrame(blocks.get(key, []))
    if cand.empty:
        continue

    # Fuzzy scores
    cand["fuzzy"] = cand["name_norm"].apply(lambda s: fuzz.token_set_ratio(a["name_norm"], s)/100.0)

    # Embedding scores
    a_text = f"{a['name']} ({a['latin'] or ''}) {a['group'] or ''}".strip()
    a_emb = embed([a_text])
    emb_scores = cosine_similarity(a_emb, B_emb[cand.index])[0]
    cand["embed"] = emb_scores

    # Rule boosts/penalties
    same_genus = (cand["genus"] == a["genus"]).fillna(False).astype(float)
    same_group = (cand["group"] == a["group"]).fillna(False).astype(float)

    # Weighted score
    cand["score"] = 0.55*cand["embed"] + 0.30*cand["fuzzy"] + 0.10*same_genus + 0.05*same_group
    best = cand.sort_values("score", ascending=False).iloc[0]
    method = "hybrid"
    if best["score"] >= 0.90:
        decision = "auto-accept"
    elif best["score"] >= 0.75:
        decision = "needs-review"
    else:
        decision = "no-match"

    matches.append({"A":a["id"], "B":best["id"], "method":method, "score":float(best["score"]), "decision":decision})

pd.DataFrame(matches).sort_values("score", ascending=False)
