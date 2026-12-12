<div align="center">

<img src="assets/banner.svg" alt="TrueOffer: check job and internship postings for scams before you reply" width="100%">

<br>

[![Live demo](https://img.shields.io/badge/Live_demo-open_TrueOffer-4F7CFF?style=for-the-badge&logoColor=white)](https://my-app-u9vxk0.adaptionlabs.app/)
[![Status](https://img.shields.io/badge/Status-prototype-FF8A5B?style=for-the-badge)](#current-status)
[![License](https://img.shields.io/badge/License-MIT-A855F7?style=for-the-badge)](LICENSE)

![Python](https://img.shields.io/badge/Python-scripts-3776AB?style=flat-square&logo=python&logoColor=white)
![HTML](https://img.shields.io/badge/Web-HTML%20%2F%20CSS%20%2F%20JS-E34F26?style=flat-square&logo=html5&logoColor=white)
![Adaption](https://img.shields.io/badge/Built_with-Adaption-7C4DFF?style=flat-square)
![Made in India](https://img.shields.io/badge/Made_for-India-138808?style=flat-square)

**[Try the demo](https://my-app-u9vxk0.adaptionlabs.app/)** · [How it works](#how-it-works) · [Dataset](#dataset) · [Get started](#getting-started) · [Team](#team)

</div>

> **Guidance, not proof.** A clean result does not mean an offer is real. Always verify the employer yourself.

---

## What is TrueOffer?

Fake job and internship offers reach students every day through WhatsApp forwards, emails and messages. **TrueOffer** lets you paste a post and instantly see the warning signs underlined, with a plain-language verdict and clear next steps.

It is built for students and job seekers in India, so it looks for the patterns that show up here: registration fees, UPI requests, early Aadhaar or PAN demands, free-email recruiters and off-platform chat groups.

## What it looks for

| | Warning sign | Why it matters |
|---|---|---|
| 💸 | **Upfront fee** | Real employers don't charge you to start work |
| 📲 | **UPI or bank transfer request** | Salary flows to you, never the other way round |
| 🪪 | **Aadhaar, PAN or OTP asked early** | ID checks come after a written offer |
| ✉️ | **Gmail or Yahoo recruiter** | Companies write from their own domain |
| ⭐ | **Guaranteed selection, no interview** | Hiring involves some screening |
| ⏰ | **Pressure to act fast** | Urgency stops you from checking |
| 💬 | **Off-platform chat link** | Telegram or WhatsApp groups hide the trail |

## How it works

```mermaid
flowchart LR
    A([📋 Paste a post]) --> B[🔍 Scan for warning signs]
    B --> C{Verdict}
    C -->|Several signs| D[🔴 High risk]
    C -->|Some signs| E[🟠 Needs checking]
    C -->|None found| F[🔵 No red flags found]
    D --> G([✅ Do this next])
    E --> G
    F --> G

    classDef start fill:#4F7CFF,stroke:#4F7CFF,color:#fff
    classDef high fill:#FF6B6B,stroke:#FF6B6B,color:#fff
    classDef mid fill:#F5A524,stroke:#F5A524,color:#111
    classDef low fill:#6F9BFF,stroke:#6F9BFF,color:#111
    classDef fin fill:#A855F7,stroke:#A855F7,color:#fff
    class A,B start
    class D high
    class E mid
    class F low
    class G fin
```

The result is never called "Safe", because a clean-looking post can still be a scam.

## Features

- **Live highlighting.** Suspicious phrases are underlined as you paste.
- **Three clear verdicts** with icons and text: High risk, Needs checking, No red flags found.
- **Reasons you can verify**, ordered by severity, with a "Do this next" checklist.
- **Help if you've already paid:** call **1930** or visit **cybercrime.gov.in**.
- **Interface in English, Hindi, Marathi and Hinglish** (partly translated, see limitations).
- **Private by design.** Recent checks stay on your device and can be deleted.

## Current status

| | Feature | State |
|---|---|---|
| ✅ | Web interface with live highlighting | Done |
| ✅ | Verdict, reasons and next steps | Done |
| ✅ | Dataset generation and validation scripts | Done |
| 🚧 | Fine-tuned model connected to the interface | In progress |
| 🚧 | Full translation of results | Planned |
| 🚧 | Screenshot upload and post reporting | Planned |

<details>
<summary><b>🧪 Try it with a sample post</b></summary>

<br>

Paste this made-up example into the demo and see how it is flagged:

```text
Hello! Work from home data entry job. Earn ₹40,000 per month, no interview,
guaranteed selection. Pay ₹1,850 registration fee via UPI to confirm your seat.
Send Aadhaar and bank details today. Reply on hrteam.jobs88@gmail.com.
Only 5 seats left, hurry!
```

Expected result: **High risk**, with the fee, UPI request, Aadhaar request, free email, guaranteed selection and pressure phrases all highlighted.

</details>

## Project structure

```text
trueoffer/
├── assets/          # banner and images
├── web/             # web interface (index.html)
├── scripts/         # dataset generation, cleaning and validation
├── data/            # small sample file only
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Getting started

<details open>
<summary><b>🌐 Run the web interface</b></summary>

<br>

```bash
git clone https://github.com/lohitaksharaina/trueoffer.git
cd trueoffer
```

Open `web/index.html` in a browser. No build step is needed.

</details>

<details>
<summary><b>🐍 Run the dataset scripts</b></summary>

<br>

```bash
pip install adaption pandas
cp .env.example .env      # add your own ADAPTION_API_KEY
python scripts/clean.py
```

Never commit your `.env` file or API key.

</details>

## Dataset

Each row is one synthetic job or internship posting (the prompt) and a JSON verdict (the completion), generated with Adaption Adaptive Data for supervised fine-tuning.

| Fraud categories | |
|---|---|
| `advance_fee` | Money requested before work starts |
| `identity_theft` | ID or documents collected early |
| `fake_check` | Fake payments or cheques |
| `mlm_pyramid` | Recruitment-based schemes |
| `fake_company` | Employer details that don't hold up |
| `data_harvesting` | Personal data collected for misuse |

<details>
<summary><b>📑 The 31 JSON keys</b></summary>

<br>

`company_name`, `opportunity_type`, `title`, `description`, `requirements`, `benefits`, `company_profile`, `language`, `industry`, `department`, `employment_type`, `required_experience`, `required_education`, `country`, `city`, `is_remote`, `currency`, `compensation_min`, `compensation_max`, `compensation_period`, `is_unpaid`, `mentions_fee_or_deposit`, `has_personal_info_request`, `has_company_logo`, `has_screening_questions`, `application_method`, `recruiter_email_type`, `has_external_chat_link`, `risk_reasoning`, `fraud_category`, `is_fraudulent`

</details>

<details>
<summary><b>🧹 Data quality checks</b></summary>

<br>

`scripts/clean.py` does the following:

- Strips code fences and rejects rows that are not valid JSON
- Rejects values outside the allowed lists
- Standardises `language` codes (`en`, `hinglish`, `hi`, `mr`, `de`)
- Reports the balance of fraud, job type, country and category

**Known issue:** an early version of the data was about 76% fraudulent, mostly US jobs, with few internships and almost no Indian or Hinglish examples. Regenerate it in separate batches (genuine jobs, genuine internships, fraudulent jobs, fraudulent internships) before training.

</details>

Only a small sample is included here (`data/sample.jsonl`). Full data: [add link or "not published"].

## Model

| | |
|---|---|
| **Status** | [not trained yet / trained with Adaption AutoScientist] |
| **Base model** | [name] |
| **Evaluation** | [precision and recall on real, held-out postings] |
| **Weights** | [Hugging Face link] |

## Current limitations

- The web demo uses simple rule-based checks, not a trained model.
- Result text is in English whichever language is selected.
- Screenshot upload, reporting and the "this looks wrong" button are not connected yet.
- It has not been tested on a large set of real postings, so it will miss some scams and flag some genuine posts.
- The synthetic dataset may not match how real scammers write.

## Privacy

In the demo, pasted text is not sent anywhere. Recent checks are saved in the browser only and can be deleted at any time. Please don't put real phone numbers, emails or ID numbers in examples or issues.

## Contributing

Issues and pull requests are welcome. Real scam examples are especially useful, with personal details removed.

## Team

<div align="center">

**Team Cyber Phoenix**

| Lohitaksha Raina | Mohan Raut |
|:---:|:---:|
| 👑 Team Leader | 🤝 Team Member |

</div>

## License

Code: MIT, see [LICENSE](LICENSE).
Dataset and model: [state the license, and check Adaption's terms and the base model's license].

---

<div align="center">

Built by Team Cyber Phoenix with [Adaption](https://adaptionlabs.ai).

**Found a suspicious offer? Check it first, then pay nothing.**

</div>
