# CSINTSY Major Course Output 2: PinoyBot

**CSINTSY · MCO 2** | Term 1, A.Y. 2026–2027

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![scikit-learn](https://img.shields.io/badge/scikit--learn-supervised%20ML-orange)
![Status](https://img.shields.io/badge/status-in%20development-yellow)

PinoyBot is a **word-level language identifier** for Filipino code-switched text. Given a tokenized passage, it predicts a language tag for every word: English (`ENG`), Filipino (`FIL`), or Other (`OTH`). The classifier is a supervised machine learning model trained on a manually annotated portion of the Corpus of Historical Filipino English (CoHFiE), using features extracted from the words themselves.

```text
Input:   ["Love", "kita", "."]
Output:  ["ENG",  "FIL",  "OTH"]
```

---

## Table of Contents

- [Overview](#overview)
- [Tag Set and Annotation Guidelines](#tag-set-and-annotation-guidelines)
- [Setup and Installation](#setup-and-installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Training and Evaluation](#training-and-evaluation)
- [Repository Structure](#repository-structure)
- [Developer Notes](#developer-notes)
- [Troubleshooting](#troubleshooting)
- [Project Status](#project-status)
- [Team](#team)
- [Deliverables](#deliverables)
- [Constraints and Academic Honesty](#constraints-and-academic-honesty)
- [Data Usage](#data-usage)
- [Acknowledgments](#acknowledgments)

---

## Overview

Filipino is morphologically rich: words are formed through affixes, infixes, and reduplication. It is also commonly **code-switched** with English, either between words (e.g., *bawal corrupt*) or inside a single word (e.g., *naglunch*, *pina-explain*). These properties make automatic language identification difficult, and accurate word-level tagging is a useful building block for NLP tasks such as machine translation, sentiment analysis, and speech recognition in multilingual settings.

PinoyBot addresses this by:

- Training a supervised classifier (e.g., decision tree or Naïve Bayes via `scikit-learn`) on **engineered features** of each word (letter composition, capitalization, character n-grams, surrounding context, and similar).
- Exposing a single function, `tag_language(tokens)`, that loads the trained model and tags every token in a passage.
- Keeping **training code separate from inference code**, so the saved model can be loaded directly by `pinoybot.py`.

---

## Tag Set and Annotation Guidelines

| Tag | Used for | Examples |
|-----|----------|----------|
| `FIL` | Filipino/Tagalog words, including loanwords in Filipino spelling and intra-word code-switching (Filipino affix + English stem) | `bawal`, `keyk`, `naglunch`, `pina-explain` |
| `ENG` | English words in English spelling, even when used in a Filipino context | `corrupt`, `salvage`, `Construction`, `Park` |
| `OTH` | Punctuation, symbols, numbers, hashtags, abbreviations, proper names, emojis, onomatopoeia | `.`, `67`, `2:00 AM`, `#BringHimHome`, `DOST`, `Luneta`, `haha`, `grr` |

**Key rules**

- **Misspellings and non-standard spellings** are tagged by intended meaning (`pde` → `FIL`, `pagmamahl` → `FIL`).
- **Abbreviations are always `OTH`**, even if they abbreviate Filipino or English words (`LOL`, `DOST`, `St`).
- **Proper names are `OTH`** regardless of origin (`Pablo`, `Quiapo`), but a descriptive English or Filipino word inside a place or group name keeps its own tag (`Park` → `ENG`).
- **Words split by a space** are tagged token by token (`mag` + `punta` → `FIL FIL`; `mag` + `switch` → `FIL ENG`).
- **Intra-word code-switching** (Filipino affix + English stem) is tagged `FIL`.

**Example annotation**

| Token | 23 | na | flood | control | projects | ang | na-award | sa | St | . | Gerrard | Construction | . |
|-------|----|----|-------|---------|----------|-----|----------|----|----|---|---------|--------------|---|
| Tag | OTH | FIL | ENG | ENG | ENG | FIL | FIL | FIL | OTH | OTH | OTH | ENG | OTH |

*"St" is an abbreviation and "Gerrard" is a name (both `OTH`), while "Construction" is an English word (`ENG`).*

---

## Setup and Installation

### Prerequisites

- **Python 3.9 or newer** (check with `python --version`) <!-- TODO: match the version your group actually uses -->
- **pip** (bundled with Python)
- **Git**

### 1. Clone the repository

```bash
git clone https://github.com/<your-org-or-username>/CSINTSY-MCO2-PinoyBot.git
cd CSINTSY-MCO2-PinoyBot
```

### 2. Create and activate a virtual environment (recommended)

A virtual environment keeps the project's dependencies isolated, which also helps the saved model load the same way on every teammate's machine.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt)**

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

A minimal `requirements.txt` looks like this (pin the versions your group trains with):

```text
scikit-learn==<version>
numpy==<version>
# pandas==<version>    # only if used in training
# joblib==<version>    # only if the model is saved with joblib
```

> **Important:** a model saved with one version of `scikit-learn` may fail or behave differently when loaded with another. Everyone should install the same pinned versions, and the model should be re-saved whenever the pinned version changes.

### 4. Verify the installation

```bash
python -c "import sklearn, numpy; print('scikit-learn', sklearn.__version__)"
python pinoybot.py
```

If both commands run without errors, you're set.

### Getting the dataset (training only)

The annotated dataset is **not included** in this repository. Only teammates who need to retrain the model require it.

1. Obtain the annotated data from the group's shared storage. <!-- TODO: say where, e.g., shared drive -->
2. Place it in a local `data/` folder (this folder is git-ignored).

Running the bot with the already-saved model does **not** require the dataset.

---

## Usage

### Tagging a passage

`pinoybot.py` exposes a single entry point, `tag_language`:

```python
from pinoybot import tag_language

tokens = ["Love", "kita", "."]
tags = tag_language(tokens)
print(tags)  # ['ENG', 'FIL', 'OTH']
```

### Input and output contract

| | Description |
|---|---|
| **Input** | A list of strings. Each string is one token of a single passage. |
| **Output** | A list of tags with the **same length and order** as the input. |
| **Valid tags** | Exactly `"ENG"`, `"FIL"`, or `"OTH"`. |

`tag_language` expects text that is **already tokenized** (words and punctuation as separate tokens). It does not split raw sentences.

### Running the bundled example

```bash
python pinoybot.py
```

### Quick sanity check

```python
from pinoybot import tag_language

tokens = ["Madami", "ang", "nag-march", "sa", "EDSA", "."]
tags = tag_language(tokens)

assert len(tags) == len(tokens)
assert all(t in {"ENG", "FIL", "OTH"} for t in tags)
print(list(zip(tokens, tags)))
```

---

## How It Works

1. **Input:** `tag_language` receives a list of word tokens.
2. **Feature extraction:** each token (and, where used, its neighboring tokens) is converted into a numeric feature vector.
3. **Prediction:** the trained classifier, loaded from disk, predicts a tag for each token.
4. **Output:** the predicted tags are returned as a list of strings.

<!-- TODO: once finalized, name the classifier and list the feature groups here in 3-5 lines (e.g., character n-grams, capitalization, vowel ratio, context features). Keep the detailed justification, hyperparameters, and results out of the README. -->

---

## Training and Evaluation

Training and evaluation are kept separate from `tag_language`. The trained model is saved to disk and loaded by `pinoybot.py` at prediction time.

<!-- TODO: replace with the real commands once the scripts exist -->

```bash
# 1. Build features, train the classifier, and save the model to model/
python training/train.py

# 2. Evaluate on the held-out test set
python training/evaluate.py
```

**Procedure**

- The annotated data is converted into a feature matrix (one row per word) and a label list (`ENG`, `FIL`, `OTH`).
- The data is split **70% training / 15% validation / 15% test**.
- The validation set is used for tuning; the test set is used only for final evaluation.
- Performance is measured with accuracy, precision, recall, and F1-score.

Detailed results and analysis are documented separately in the project report.

---

## Repository Structure

<!-- TODO: update to match the actual layout -->

```text
CSINTSY-MCO2-PinoyBot/
├── pinoybot.py              # tag_language entry point (loads the trained model)
├── model/
│   └── trained_model.pkl    # saved classifier
├── training/
│   ├── features.py          # feature extraction (shared with pinoybot.py)
│   ├── train.py             # trains the model and saves it
│   └── evaluate.py          # metrics on the held-out test set
├── data/                    # local only, git-ignored (not in the repo)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Developer Notes

- **Keep `tag_language` and its return format intact.** The function name, input type, and output type must not change, because automated checking relies on them.
- **Share one feature-extraction function** between training and inference so the two never drift apart.
- **Load the model relative to the file's location**, not the working directory, so it works when called from anywhere:

  ```python
  import os, pickle

  MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "trained_model.pkl")
  with open(MODEL_PATH, "rb") as f:
      model = pickle.load(f)
  ```

- **Load the model once** (at module import) instead of on every call, so repeated tagging stays fast.
- **Handle edge cases gracefully:** an empty token list should return an empty list, and every output tag must be one of the three valid labels.
- **Commit the trained model file** so teammates and the final submission can run the bot without retraining.
- **Do not commit the dataset** or virtual environment folders.

Suggested `.gitignore` entries:

```text
.venv/
__pycache__/
*.pyc
data/
.ipynb_checkpoints/
```

---

## Troubleshooting

| Problem | Likely cause and fix |
|---------|----------------------|
| `ModuleNotFoundError: No module named 'sklearn'` | Dependencies aren't installed, or the virtual environment isn't active. Activate it and run `pip install -r requirements.txt`. |
| `FileNotFoundError` for the model file | The model path is wrong or the file isn't committed. Load it relative to `__file__` (see Developer Notes). |
| Warnings or errors when unpickling the model | `scikit-learn` version mismatch. Install the pinned version, or retrain and re-save the model. |
| `Activate.ps1 cannot be loaded` (Windows PowerShell) | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use Command Prompt instead. |
| Output list length differs from the input | Features were built per sentence instead of per token. Ensure exactly one prediction per token. |
| Every token is tagged `FIL` | The skeleton's placeholder is still active. Replace the default return statement with the model's predictions. |

---

## Project Status

- [ ] Dataset annotation completed and validated
- [ ] Feature engineering
- [ ] Model training with the 70-15-15 split
- [ ] Evaluation on the test set
- [ ] `tag_language` implemented in `pinoybot.py`
- [ ] Trained model file saved and loading correctly
- [ ] Final source zip prepared
- [ ] Report written (PDF)

**Deadline:** <!-- TODO: confirm the date with the specs/instructor -->

---

## Team

<!-- TODO: fill in group name, section, and members -->

**Group Name:** `<group name>` · **Section:** `<section>`

| Member | Contributions |
|--------|---------------|
| `<Last, First>` | `<e.g., annotation, feature engineering, model training>` |
| `<Last, First>` | `<...>` |
| `<Last, First>` | `<...>` |
| `<Last, First>` | `<...>` |

---

## Deliverables

The submission consists of:

1. **A zip file of the source code**, containing:
   - All files needed to run the bot, including `pinoybot.py` and the trained model file
   - The training code (may be placed in a separate folder)
2. **A PDF report**, submitted separately from this repository's README.

The dataset does not need to be included in the zip, but the group must be ready to present it upon request.

---

## Constraints and Academic Honesty

This project follows its specifications:

- The model learns from **features of the word itself**. No English or Tagalog dictionary is used to directly look up a word's language. Dictionaries and language resources may only be used to help identify useful features.
- **No existing language identification models** are used.
- All code is written by the group. No code is copied in full or in part from the internet or other sources.
- Every member is expected to be able to explain any part of the submitted work.

---

## Data Usage

The annotation work done for this project may be used in future research to advance NLP for Philippine languages.

---

## Acknowledgments

- **Center for Language Technologies (CeLT)** for providing the dataset used in this project.
- **Corpus of Historical Filipino English (CoHFiE)**, the source of the code-switched text data.
- **Our course instructor**, for the project specifications, guidance, and clarifications on the annotation process. <!-- TODO: add any other people who helped -->
- **Our groupmates and fellow annotators**, for the careful labeling and validation work that the model is built on.
- The [scikit-learn](https://scikit-learn.org/) project and its documentation, for the machine learning tools and references used in training and evaluation.


