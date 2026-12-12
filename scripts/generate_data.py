"""Generate the TrueOffer fraud dataset in four separate batches.

Run a trial first:  python scripts/generate_data.py --trial
Full run:           python scripts/generate_data.py
"""
import os
import sys

from adaption import Adaption  # check this import against Adaption's quickstart

if not os.environ.get("ADAPTION_API_KEY"):
    sys.exit("Set ADAPTION_API_KEY first (see .env.example). Never hardcode the key.")

client = Adaption()  # reads ADAPTION_API_KEY from the environment

BASE_PROMPT = """
Supervised instruction dataset for detecting fraudulent job and internship postings.

THIS BATCH
Every posting is a {label} {kind}. Set opportunity_type to "{kind}" and
is_fraudulent to {flag}.
{batch_rules}

PROMPT RULES
- Each prompt contains ONE realistic posting as plain text: title, company name,
  location or country, pay (if listed), description, requirements and how to apply.
- End every prompt with a request to assess the posting and return the JSON.
- Never use "scam", "fraud", "phishing" or fraud category names inside the posting.
- Vary industries, company sizes, tones and writing quality.
- About 60% from India; the rest across US, GB, CA, AE, SG and DE.
- About 15% in Hinglish, Hindi or Marathi.

COMPLETION RULES
Output raw JSON only, starting with {{ and ending with }}. No code fences or extra text.
Use exactly these 31 keys in this order:
company_name, opportunity_type, title, description, requirements, benefits,
company_profile, language, industry, department, employment_type,
required_experience, required_education, country, city, is_remote, currency,
compensation_min, compensation_max, compensation_period, is_unpaid,
mentions_fee_or_deposit, has_personal_info_request, has_company_logo,
has_screening_questions, application_method, recruiter_email_type,
has_external_chat_link, risk_reasoning, fraud_category, is_fraudulent

ALLOWED VALUES (never invent others)
- employment_type: "full_time" | "part_time" | "contract" | "internship"
- required_experience: "none" | "entry" | "mid" | "senior"
- required_education: "none" | "high_school" | "bachelors" | "masters"
- language: "en" | "hinglish" | "hi" | "mr" | "de"
- country: ISO 3166-1 alpha-2 code, never null
- currency: ISO 4217 code or null
- compensation_period: "hourly" | "daily" | "weekly" | "monthly" | "annual" | null
- application_method: "platform_apply" | "email" | "external_url" | "messaging_app"
- recruiter_email_type: "corporate" | "free_webmail" | "missing"
- fraud_category: "none" | "advance_fee" | "identity_theft" | "fake_check" |
  "mlm_pyramid" | "fake_company" | "data_harvesting"

LOGIC
- If unpaid or pay is not stated, all four compensation and currency fields are null.
- Use null for any text field not stated in the posting.
- has_company_logo is true only if the posting mentions a logo.
- If several application methods appear, use the first of: messaging_app,
  external_url, email, platform_apply.
- risk_reasoning: 1-2 sentences citing only evidence found in the posting.
"""

GENUINE_RULES = """fraud_category is "none". At least 25% must be hard negatives: small
firms using Gmail or WhatsApp, unpaid NGO or startup internships, missing salary or
benefits, "we never charge fees", or ID requested only after a written offer."""

FRAUD_RULES = """fraud_category is never "none". Spread rows evenly across the six fraud
types. Include polished, subtle cases. fake_company postings must show visible
evidence such as contradictory company details. Do not create money mule cases."""

# (label, kind, rows)
BATCHES = [
    ("GENUINE", "job", 400),
    ("GENUINE", "internship", 400),
    ("FRAUDULENT", "job", 100),
    ("FRAUDULENT", "internship", 100),
]

trial = "--trial" in sys.argv

for label, kind, rows in BATCHES:
    genuine = label == "GENUINE"
    prompt = BASE_PROMPT.format(
        label=label,
        kind=kind,
        flag="false" if genuine else "true",
        batch_rules=GENUINE_RULES if genuine else FRAUD_RULES,
    )
    client.datasets.invent(
        dataset_prompt=prompt,
        rows=50 if trial else rows,
        training_type="instruction_dataset",
        name=f"fraud-detection-{label.lower()}-{kind}" + ("-trial" if trial else ""),
    )
    print(f"Started: {label} {kind} ({50 if trial else rows} rows)")
