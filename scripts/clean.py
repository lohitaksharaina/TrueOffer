"""Clean the generated fraud dataset and report its balance."""
import json
import re
import sys
from collections import Counter

import pandas as pd

INPUT = sys.argv[1] if len(sys.argv) > 1 else "job_posting_fraud_eval.csv"
OUTPUT = "clean.jsonl"

ALLOWED = {
    "opportunity_type": {"job", "internship"},
    "employment_type": {"full_time", "part_time", "contract", "internship"},
    "required_experience": {"none", "entry", "mid", "senior"},
    "required_education": {"none", "high_school", "bachelors", "masters"},
    "application_method": {"platform_apply", "email", "external_url", "messaging_app"},
    "recruiter_email_type": {"corporate", "free_webmail", "missing"},
    "fraud_category": {"none", "advance_fee", "identity_theft", "fake_check",
                       "mlm_pyramid", "fake_company", "data_harvesting"},
}
OPTIONAL = {"compensation_period": {"hourly", "daily", "weekly", "monthly", "annual"}}
LANG = {"english": "en", "en": "en", "hinglish": "hinglish", "hindi": "hi",
        "hi": "hi", "marathi": "mr", "mr": "mr", "german": "de", "de": "de"}

df = pd.read_csv(INPUT)
kept, dropped = [], Counter()

for prompt, completion in zip(df.enhanced_prompt, df.enhanced_completion):
    text = re.sub(r"^```\w*|```$", "", str(completion).strip()).strip()
    try:
        obj = json.loads(text)
    except json.JSONDecodeError:
        dropped["invalid JSON"] += 1
        continue
    if not isinstance(obj, dict):
        dropped["not an object"] += 1
        continue

    obj["language"] = LANG.get(str(obj.get("language", "")).lower())
    if obj["language"] is None:
        dropped["bad language"] += 1
        continue
    if not obj.get("country"):
        dropped["missing country"] += 1
        continue
    if any(obj.get(k) not in v for k, v in ALLOWED.items()):
        dropped["value not allowed"] += 1
        continue
    if any(obj.get(k) is not None and obj.get(k) not in v for k, v in OPTIONAL.items()):
        dropped["bad compensation_period"] += 1
        continue
    if obj["is_fraudulent"] != (obj["fraud_category"] != "none"):
        dropped["label and category disagree"] += 1
        continue
    kept.append((prompt, obj))

with open(OUTPUT, "w", encoding="utf-8") as f:
    for prompt, obj in kept:
        row = {"prompt": prompt, "completion": json.dumps(obj, ensure_ascii=False)}
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

print(f"Kept {len(kept)} of {len(df)} rows. Dropped: {dict(dropped)}")
objs = [o for _, o in kept]
total = max(len(objs), 1)
print(f"Fraudulent: {sum(o['is_fraudulent'] for o in objs) / total:.0%}")
print(f"India: {sum(o['country'] == 'IN' for o in objs) / total:.0%}")
for key in ("opportunity_type", "fraud_category", "language"):
    print(key, dict(Counter(o[key] for o in objs)))
