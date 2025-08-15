import pandas as pd
import requests
import time

# STEP 1: SETUP
API_KEY = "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"
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "mistralai/mixtral-8x7b-instruct"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# STEP 2: ACCURACY-OPTIMIZED PROMPT
SYSTEM_PROMPT = """
You are a domain expert working for Unique Biotech, a manufacturer of probiotic strains and finished formulations.

You will be given content from a company's homepage, about page, and product/services page. Your job is to classify the company based only on this content — DO NOT guess from name alone.

Follow these strict guidelines:

---

STEP 1 — Relevancy Classification:
- ✅ **Perfect Competitor**: ONLY IF the company clearly states that they **develop**, **own**, **research**, or **patent** probiotic strains.
  - Look for terms like: "our proprietary strain", "in-house developed probiotic", "patented Lactobacillus", etc.
  - Do NOT mark Perfect Competitor just for selling probiotics or mentioning R&D — they must develop their own strains or IP.

- ✅ **Relevant**: If the company sells, manufactures, or distributes probiotics, but there's **no clear sign they develop strains**.
  - Accept signals like: gut health capsules, probiotic ingredients, fermented foods, synbiotics, nutraceuticals, etc.

- ❌ **Not Relevant**: If there’s **no evidence** of probiotic involvement. Even if the company is in Pharma, Nutra, or F&B — don’t assume.
  - Disqualify if they only do generic vitamins, general wellness, software, dairy, or nutrition with no probiotic mention.

- ⚠️ **Not Sure**: If the content is too vague, incomplete, or unclear — prefer Not Sure over guessing.

---

STEP 2 — Assign Additional Fields:

- **Scope**: Pharma, Nutra, F&B, Gummies (list multiple if needed), or "N/A"
- **Type**: Bulk (ingredients/raw), Formulation (finished products), or "N/A"
- **Segment**: Choose one or more from: Manufacturer, Distributor, CDMO, CMO, CRO, Marketer, Online Brand

---

📦 Output Format (exactly this, one per line, no Markdown or bullets):

Company: ...
Scope: ...
Type: ...
Segment: ...
Relevancy: ...
Reason: ...
Remarks: ...
Website: ...

---

✅ Examples:

- **Chr. Hansen** → Perfect Competitor (mentions developing and patenting their own strains)
- **Probi AB** → Perfect Competitor (clinical development and licensing of probiotic strains)
- **DSM Firmenich** → Relevant (sells probiotic ingredients, no claim of development)
- **Zydus Lifesciences** → Relevant (has probiotic formulations, but no mention of strain IP)
- **Sanofi** → Not Relevant (pharma focus, but no probiotic offerings)
- **Biocon** → Not Sure (pharma company, website doesn't show probiotic relevance)

---

Only output those 8 labeled lines. No extra explanation. Use "N/A" if information is missing.
"""

# STEP 3: CLASSIFIER FUNCTION
def classify_company(name, homepage, about, product, website):
    full_text = f"""
Company: {name}
Website: {website}

--- HOMEPAGE ---
{homepage}

--- ABOUT ---
{about}

--- PRODUCTS ---
{product}
"""

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": full_text}
        ],
        "temperature": 0.2
    }

    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=60)
        data = response.json()
        result_text = data["choices"][0]["message"]["content"]
        print(f"\n🧠 RAW LLM RESPONSE:\n{result_text}\n")
        return parse_response(result_text)
    except Exception as e:
        print(f"❌ Error for {name}: {e}")
        return ["Parse Error"] * 8

# STEP 4: RESPONSE PARSER
def parse_response(response):
    fields = {}
    for label in ["Company", "Scope", "Type", "Segment", "Relevancy", "Reason", "Remarks", "Website"]:
        value = next(
            (line.split(":", 1)[1].strip() for line in response.split("\n") if line.strip().lower().startswith(label.lower())),
            "N/A"
        )
        fields[label] = value
    return [fields[k] for k in ["Company", "Scope", "Type", "Segment", "Relevancy", "Reason", "Remarks", "Website"]]

# STEP 5: RUNNER
def run_classification(input_file="scraped_data.csv", output_file="profiling_results.csv"):
    df = pd.read_csv(input_file)
    results = []

    for i, row in df.iterrows():
        print(f"🔍 Classifying {i+1}/{len(df)}: {row['Company Name']}")
        result = classify_company(
            row["Company Name"],
            row["Homepage Text"],
            row["About Text"],
            row["Product Text"],
            row["Website"]
        )
        results.append(result)
        time.sleep(2)

    result_df = pd.DataFrame(results, columns=[
        "Company", "Scope", "Type", "Segment", "Relevancy", "Reason", "Remarks", "Website"
    ])
    result_df.to_csv(output_file, index=False)
    print(f"\n✅ Done! Saved to {output_file}")

# RUN MAIN
if __name__ == "__main__":
    run_classification()
