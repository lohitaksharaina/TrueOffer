<div align="center">

<img src="assets/banner.svg" alt="TrueOffer: check job and internship postings for scams" width="100%">

<br>

[![Live demo](https://img.shields.io/badge/Live%20demo-open%20app-4F7CFF?style=for-the-badge)](https://my-app-u9vxk0.adaptionlabs.app/)
[![Training results](https://img.shields.io/badge/Training%20results-view%20charts-A855F7?style=for-the-badge)](https://training-a-model-to-spot-fraudulent-job-postings.adaptionlabs.app/)
[![License: MIT](https://img.shields.io/badge/License-MIT-FF8A5B?style=for-the-badge)](LICENSE)

![Model](https://img.shields.io/badge/Model-Gemma%204%2031B%20IT-6D28D9?style=flat-square)
![Trained with](https://img.shields.io/badge/Trained%20with-Adaption%20AutoScientist-4F7CFF?style=flat-square)
![Dataset](https://img.shields.io/badge/Dataset-19%2C677%20rows-A855F7?style=flat-square)
![Focus](https://img.shields.io/badge/Focus-India-FF8A5B?style=flat-square)

**Paste a job or internship posting. See what it's hiding.**

[Live demo](https://my-app-u9vxk0.adaptionlabs.app/) ·
[Training results](https://training-a-model-to-spot-fraudulent-job-postings.adaptionlabs.app/) ·
[How it works](#how-it-works) ·
[Dataset](#dataset) ·
[Model](#model) ·
[Team](#team)

</div>

---

> **Guidance, not proof.** A clean result does not mean an offer is real. Always verify the employer yourself.

## About

Fake jobs and internships cost students money, identity documents and trust, and they often arrive as WhatsApp forwards. **TrueOffer** helps students and job seekers in India check a posting before they reply or pay.

Paste a posting and TrueOffer returns a risk level, the reasons behind it and what to do next. It was built for **PS 01: Intelligent Detection of Fraudulent Job & Internship Opportunities**.

**Team:** Cyber Phoenix (Lohitaksha Raina (Team Leader), Mohan Raut)

## What it looks for

| Warning sign | Example |
|---|---|
| 💸 Upfront fees | "Pay a refundable registration or training deposit to confirm your seat" |
| 🏦 UPI or bank requests | "Send the amount by UPI to activate your joining" |
| 🪪 Early ID demands | Aadhaar, PAN or bank details asked before any interview |
| 📧 Free email contacts | Recruiter writes from a Gmail or Yahoo address |
| 💬 Off-platform chat | "Message us on WhatsApp or Telegram to apply" |
| ⏱️ Pressure and guarantees | "Guaranteed selection", "last 3 seats", "reply in 1 hour" |
| 🎭 Fake companies | Contradictory company details, no verifiable presence |
| 🕸️ Pyramid schemes | Pay to join, earn by recruiting others |

## How it works

```mermaid
flowchart LR
    A[Paste a posting] --> B[Trained model reads it]
    B --> C{Risk level}
    C -->|High risk| D[Reasons and next steps]
    C -->|Needs checking| D
    C -->|No red flags found| D
    D --> E[Already paid? Call 1930 or visit cybercrime.gov.in]

    style A fill:#4F7CFF,color:#fff,stroke:#4F7CFF
    style B fill:#A855F7,color:#fff,stroke:#A855F7
    style C fill:#FF8A5B,color:#fff,stroke:#FF8A5B
    style D fill:#6D28D9,color:#fff,stroke:#6D28D9
    style E fill:#1F4BFF,color:#fff,stroke:#1F4BFF
```

- **Three result levels:** High risk, Needs checking and No red flags found. It never says "Safe".
- **Plain-language reasons** that point to evidence in the posting.
- **A "Do this next" checklist** and the national helpline details for anyone who has already paid.
- **No sign-up.** The interface works in English, Hindi, Marathi and Hinglish.

## Project status

| Part | Status |
|---|---|
| Dataset prompt and schema (31 fields) | ✅ Done |
| Synthetic dataset, augmented to 19,677 rows | ✅ Done |
| Dataset analysis with Visualize | ✅ Done |
| Model trained with AutoScientist (Gemma 4 31B IT) | ✅ Done |
| Web app connected to the trained model | ✅ Done |
| Precision and recall on real, held-out postings | 🚧 Planned |
| Rebalanced dataset (more genuine and Indian internship rows) | 🚧 Planned |
| Screenshot upload | 🚧 Planned |
| Published model weights | 🚧 Planned |

## Dataset

Each row is one synthetic job or internship posting (the prompt) and a JSON verdict (the completion). It was created with **Adaption Invent-a-Dataset** and augmented with **Adaptive Data**, for supervised instruction tuning.

- **Size:** 19,677 rows
- **Coverage:** jobs and internships across many industries, in English plus Hinglish and regional phrasing, for IN, US, GB, CA, AE, SG and DE
- **Hard negatives:** genuine small firms using Gmail or WhatsApp, unpaid NGO internships, roles with no salary listed
- **Hard positives:** polished corporate-style postings that quietly ask for upfront payment, bank details or off-platform KYC

<details>
<summary><b>The 31 JSON fields</b></summary>

<br>

`company_name`, `opportunity_type`, `title`, `description`, `requirements`, `benefits`, `company_profile`, `language`, `industry`, `department`, `employment_type`, `required_experience`, `required_education`, `country`, `city`, `is_remote`, `currency`, `compensation_min`, `compensation_max`, `compensation_period`, `is_unpaid`, `mentions_fee_or_deposit`, `has_personal_info_request`, `has_company_logo`, `has_screening_questions`, `application_method`, `recruiter_email_type`, `has_external_chat_link`, `fraud_category`, `is_fraudulent`, `risk_reasoning`.

**Fraud categories:** `advance_fee`, `identity_theft`, `fake_check`, `mlm_pyramid`, `fake_company`, `data_harvesting`.

</details>

<details>
<summary><b>Data quality checks (<code>scripts/clean.py</code>)</b></summary>

<br>

- Strips code fences and rejects rows that are not valid JSON
- Rejects values outside the allowed lists
- Standardises `language` codes (`en`, `hinglish`, `hi`, `mr`, `de`)
- Rejects rows where `is_fraudulent` and `fraud_category` disagree
- Reports the balance of fraud share, job type, country and category

</details>

<details>
<summary><b>Known issue: dataset balance</b></summary>

<br>

Analysis with Visualize showed that the sampled records were about 72% fraudulent, dominated by US jobs, with few internships, little India and Hinglish content and almost no `mlm_pyramid` rows. A model trained on skewed data can learn to over-flag postings.

Planned fix: regenerate in four separate batches (genuine jobs, genuine internships, fraudulent jobs, fraudulent internships) with a larger India and Hinglish share, validate every row, then retrain.

</details>

Only a small sample is included in this repository (`data/sample.jsonl`).

## Model

| | |
|---|---|
| **Base model** | Gemma 4 31B IT |
| **Method** | Instruction tuning with Adaption AutoScientist |
| **Training data** | 19,677-row synthetic dataset (see above) |
| **AutoScientist win rate** | Adapted model preferred 59% of the time, base model 41% |
| **Training metrics** | Train and validation loss tracked over about 400 steps |
| **Results page** | [Training results and charts](https://training-a-model-to-spot-fraudulent-job-postings.adaptionlabs.app/) |
| **Weights** | Not published yet. The model runs through the Adaption app. |

The win rate compares the adapted model with the base model on AutoScientist's evaluation. **It is not a fraud-detection accuracy score.** Precision and recall on real, held-out postings have not been measured yet.

## Project structure

```
TrueOffer/
├── assets/          # banner and logo
├── scripts/         # dataset generation, cleaning and validation
├── data/            # small sample file only
├── web/             # interface code (if included)
├── .env.example
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

## Getting started

```bash
git clone https://github.com/lohitaksharaina/TrueOffer.git
cd TrueOffer
pip install -r requirements.txt
cp .env.example .env     # add your own ADAPTION_API_KEY
```

**Try the app:** open the [live demo](https://my-app-u9vxk0.adaptionlabs.app/).

**Generate the dataset** (run a 50-row trial first):

```bash
python scripts/generate_data.py --trial
python scripts/generate_data.py
```

**Clean and check a downloaded dataset:**

```bash
python scripts/clean.py your_dataset.csv
```

Never commit your `.env` file or API key.

## Current limitations

- Not yet tested on a large set of real postings, so it will miss some scams and flag some genuine ones.
- The training data is synthetic and currently skewed toward fraud and US jobs, so Indian internships and Hinglish messages are the weakest area.
- The win rate is a comparison with the base model, not a measure of accuracy.
- Screenshot upload and report buttons are not connected yet.
- A scam can look perfectly genuine, so a "No red flags found" result is never a guarantee.

## Privacy

Please don't put real phone numbers, emails or ID numbers in examples, issues or pull requests. The interface is designed so that pasted text is not stored by the project.

## Contributing

Issues and pull requests are welcome. Real scam examples are especially useful, with personal details removed.

## Team

**Team Cyber Phoenix**

| Name | Role |
|---|---|
| Lohitaksha Raina | Team Leader |
| Mohan Raut | Team Member |

## License

Code: MIT, see [LICENSE](LICENSE).
Dataset and model: subject to Adaption's terms and the Gemma license. Check both before reusing them.

## Acknowledgements

Built with [Adaption](https://adaptionlabs.ai) (Invent-a-Dataset, Adaptive Data, Visualize and AutoScientist).

<div align="center">

**Check before you reply. Never pay to get a job.**

</div>
