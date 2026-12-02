# CSINTSY Major Course Output 2: PinoyBot
 
**CSINTSY · MCO 2** | Term 1, A.Y. 2026–2027
 
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![scikit-learn](https://img.shields.io/badge/scikit--learn-random%20forest-orange)
![Status](https://img.shields.io/badge/status-in%20review-yellow)
 
PinoyBot is a **word-level language identifier** for Filipino code-switched text. Given a tokenized passage, it predicts a language tag for every word: English (`ENG`), Filipino (`FIL`), or Other (`OTH`). The classifier is a supervised **random forest** model trained on a manually annotated portion of the Corpus of Historical Filipino English (CoHFiE), using features extracted from the words themselves.
 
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
- [Known Limitations](#known-limitations)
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
 
- Training a supervised **random forest classifier** (`scikit-learn`) on **engineered features** of each word (letter composition, capitalization, prefixes and suffixes, and the previous token's punctuation).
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
- **Jupyter** (only needed to open the training notebook; installed in step 3)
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
 
This repository does not ship a `requirements.txt`, so install the packages directly:
 
```bash
pip install --upgrade pip
pip install scikit-learn numpy
pip install pandas notebook   # only needed to run the training notebook
```
 
<!-- TODO: pin the exact versions your group trained with, e.g. scikit-learn==<version>, and list them here. -->
 
> **Important:** a model saved with one version of `scikit-learn` may fail or behave differently when loaded with another. Everyone should use the same `scikit-learn` version the model was trained with, and the model should be re-saved whenever that version changes.
 
### 4. Verify the installation
 
```bash
python -c "import sklearn, numpy; print('scikit-learn', sklearn.__version__)"
cd pinoybot
python pinoybot.py
```
 
If both commands run without errors, you're set.
 
### Getting the dataset (training only)
 
The annotated dataset, `final_dataset.csv`, is **not included** in this repository or in the submission zip. Only teammates who need to retrain the model require it.
 
1. Obtain the annotated data from the group's shared storage. <!-- TODO: say where, e.g., shared drive -->
2. Place it at `pinoybot/training/final_dataset.csv` (this file is kept local and git-ignored).
Running the bot with the already-saved model does **not** require the dataset.
 
---
 
## Usage
 
### Tagging a passage
 
`pinoybot/pinoybot.py` exposes a single entry point, `tag_language`. Run the following from inside the `pinoybot/` folder:
 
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
cd pinoybot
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
2. **Feature extraction:** each token is converted into a dictionary of features by the shared module `training/features.py`, then turned into a numeric feature matrix by a `DictVectorizer`.
3. **Prediction:** the trained random forest classifier, loaded from `trained_model.pkl`, predicts a tag for each token.
4. **Output:** the predicted tags are returned as a list of strings.
**Classifier:** `RandomForestClassifier` (`scikit-learn`, 300 trees), bundled with its `DictVectorizer` in a single saved pipeline.
 
**Feature groups** (extracted from the word itself):
 
- **Length and composition:** token length, whether it is all digits or contains digits, whether it has characters outside the English alphabet, `ñ`, and hyphens, and whether it contains `ñ`.
- **Letter makeup:** the ratio of English vowels to total characters.
- **Capitalization:** whether the first letter is capitalized and whether the letters are all capitalized.
- **Affixes:** the first two and three characters (prefixes) and the last two and three characters (suffixes) of the token.
- **Context:** whether the previous token is a period, which helps with sentence-initial capitalization.
Detailed justification, hyperparameter tuning, and results are in the project report.
 
---
 
## Training and Evaluation
 
Training and evaluation are kept separate from `tag_language`. Both are done in the notebook `pinoybot/training/train.ipynb`; the resulting model is saved to `pinoybot/trained_model.pkl` and loaded by `pinoybot.py` at prediction time.
 
To retrain (requires `final_dataset.csv`, see [Getting the dataset](#getting-the-dataset-training-only)):
 
```bash
jupyter notebook pinoybot/training/train.ipynb
```
 
Then run all cells. The notebook builds the features, trains the classifier, evaluates it, and saves the model.
 
**Procedure**
 
- The annotated data is converted into a feature matrix (one row per word) and a label list (`ENG`, `FIL`, `OTH`).
- The data is split **70% training / 15% validation / 15% test**.
- The validation set is used to tune hyperparameters (scored by accuracy).
- The final model is refit on the training and validation sets combined (85% of the data) using the best hyperparameters.
- The untouched 15% test set is used only for the final evaluation.
- Performance is measured with accuracy, precision, recall, and F1-score.
**Result at a glance:** the final model reaches about **93.97% accuracy** on the held-out test set, with its strongest scores on `FIL` and `OTH`.
 
Detailed results and analysis are documented separately in the project report.
 
---
 
## Repository Structure
 
```text
CSINTSY-MCO2-PinoyBot/
├── pinoybot/
│   ├── pinoybot.py              # tag_language entry point (loads trained_model.pkl)
│   ├── trained_model.pkl        # saved DictVectorizer + RandomForestClassifier pipeline
│   └── training/
│       ├── features.py          # shared 25-feature extraction module
│       ├── train.ipynb          # 70-15-15 split, model training, and evaluation notebook
│       └── final_dataset.csv    # local annotated dataset (excluded from submission zip)
├── .gitignore
└── README.md
```
 
---
 
## Developer Notes
 
- **Keep `tag_language` and its return format intact.** The function name, input type, and output type must not change, because automated checking relies on them.
- **Share one feature-extraction module** (`training/features.py`) between training and inference so the two never drift apart.
- **Load the model relative to the file's location**, not the working directory, so it works when called from anywhere:
```python
import os, pickle
 
MODEL_PATH = os.path.join(os.path.dirname(__file__), "trained_model.pkl")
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
.ipynb_checkpoints/
pinoybot/training/final_dataset.csv
```
 
---
 
## Known Limitations
 
- **Limited context:** the model only checks whether the previous token is a period. It does not look at the next token.
- **Ambiguous words** (like *mage*) may be tagged inconsistently.
- **Domain dependence:** it relies on its training data, so other domains or slang may perform worse.
- **Pre-tokenized input:** raw sentences must be split into tokens before tagging.
- **Evaluation:** a single 70-15-15 split was used, without K-fold cross-validation.
---
 
## Troubleshooting
 
| Problem | Likely cause and fix |
|---------|----------------------|
| `ModuleNotFoundError: No module named 'sklearn'` | Dependencies aren't installed, or the virtual environment isn't active. Activate it and run `pip install scikit-learn numpy`. |
| `FileNotFoundError` for the model file | The model path is wrong or the file isn't committed. Load `trained_model.pkl` relative to `__file__` (see Developer Notes). |
| `ModuleNotFoundError: No module named 'pinoybot'` | Python is not running from the right folder. Run from inside `pinoybot/`, or use `from pinoybot.pinoybot import tag_language` from the repository root. |
| Warnings or errors when unpickling the model | `scikit-learn` version mismatch. Install the version the model was trained with, or retrain and re-save the model. |
| `FileNotFoundError` for `final_dataset.csv` in the notebook | The dataset is not in the repository. Place it at `pinoybot/training/final_dataset.csv` (see Getting the dataset). |
| `Activate.ps1 cannot be loaded` (Windows PowerShell) | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use Command Prompt instead. |
| Output list length differs from the input | Features were built per sentence instead of per token. Ensure exactly one prediction per token. |
| Every token is tagged `FIL` | The skeleton's placeholder is still active. Replace the default return statement with the model's predictions. |
 
---
 
## Project Status
 
- [x] Dataset annotation completed and validated
- [x] Feature engineering
- [x] Model training with the 70-15-15 split
- [x] Evaluation on the test set
- [x] `tag_language` implemented in `pinoybot.py`
- [x] Trained model file saved and loading correctly
- [ ] Final source zip prepared
- [ ] Report written (PDF)
**Deadline:** <!-- TODO: confirm the date with the specs/instructor -->
 
---
 
## Team
 
**Group Name:** Who's Gonna Tell Aviv? (WGTA) · **Section:** <!-- TODO: fill in section -->
 
| Member | Contributions |
|--------|---------------|
| Chan, Santino | Report, data annotation, features, model training, `pinoybot.py` implementation |
| Dizon, Carl John | Report, data annotation, features, model training, `pinoybot.py` implementation |
| Guzman, Kyne | Report, data annotation, features, model training, `pinoybot.py` implementation |
| Pielago, James C. | Report, data annotation, features, model training, `pinoybot.py` implementation |
 
---
 
## Deliverables
 
The submission consists of:
 
1. **A zip file of the source code**, containing:
   - All files needed to run the bot, including `pinoybot/pinoybot.py` and `pinoybot/trained_model.pkl`
   - The training code in `pinoybot/training/` (`features.py` and `train.ipynb`)
2. **A PDF report**, submitted separately from this repository's README.
The dataset (`final_dataset.csv`) does not need to be included in the zip, but the group must be ready to present it upon request.
 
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
- **Dr. Thomas James C. Tiam-Lee**, for the project specifications, guidance, and clarifications on the annotation process.
- **The entire WGTA group**, for the careful labeling and validation work that the model is built on.
- The [scikit-learn](https://scikit-learn.org/) project and its documentation, for the machine learning tools and references used in training and evaluation.
 