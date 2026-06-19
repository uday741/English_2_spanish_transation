src/utils.py
import re
from bs4 import BeautifulSoup


def normalize(text):
    """
    Replace all digits with XXXX and normalize spaces.
    """
    text = re.sub(r"\d+", "XXXX", text)
    text = " ".join(text.split())
    return text


def extract_text(html):
    """
    Extract visible text from HTML.
    """
    soup = BeautifulSoup(html, "lxml")

    texts = []

    for node in soup.find_all(string=True):
        if node.parent.name in ["script", "style"]:
            continue

        text = node.strip()

        if text:
            texts.append(text)

    return texts


def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
src/train.py
import os
import json

from utils import (
    normalize,
    extract_text,
    read_file
)

TRAIN_DIR = "../data/training"
MODEL_FILE = "../models/translation_memory.json"


memory = {}


def process_year(year_path):

    en_dir = os.path.join(year_path, "english")
    es_dir = os.path.join(year_path, "spanish")

    for file in os.listdir(en_dir):

        en_file = os.path.join(en_dir, file)
        es_file = os.path.join(es_dir, file)

        if not os.path.exists(es_file):
            print("Missing Spanish:", file)
            continue

        en_html = read_file(en_file)
        es_html = read_file(es_file)

        en_text = extract_text(en_html)
        es_text = extract_text(es_html)

        if len(en_text) != len(es_text):
            print(
                f"WARNING mismatch {file}: "
                f"EN={len(en_text)} ES={len(es_text)}"
            )

        for en, es in zip(en_text, es_text):

            key = normalize(en)
            value = normalize(es)

            if key:
                memory[key] = value


years = sorted(
    os.listdir(TRAIN_DIR),
    key=int
)

for year in years:

    print("Processing year", year)

    process_year(
        os.path.join(TRAIN_DIR, year)
    )


os.makedirs("../models", exist_ok=True)

with open(
    MODEL_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        memory,
        f,
        indent=4,
        ensure_ascii=False
    )


print("Training completed")
print("Total mappings:", len(memory))
src/infer.py
import os
import json

from bs4 import BeautifulSoup

from utils import (
    normalize,
    read_file,
    write_file
)


INPUT_DIR = "../data/inference/27/english"
OUTPUT_DIR = "../data/output/27/spanish"

MODEL_FILE = "../models/translation_memory.json"


with open(
    MODEL_FILE,
    "r",
    encoding="utf-8"
) as f:
    memory = json.load(f)


os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)


for file in os.listdir(INPUT_DIR):

    path = os.path.join(
        INPUT_DIR,
        file
    )

    html = read_file(path)

    soup = BeautifulSoup(
        html,
        "lxml"
    )


    for node in soup.find_all(string=True):

        if node.parent.name in [
            "script",
            "style"
        ]:
            continue


        original = node.strip()

        if not original:
            continue


        key = normalize(original)


        if key in memory:

            translated = memory[key]

            # preserve spaces around text
            new_node = node.replace(
                original,
                translated
            )

            node.replace_with(
                new_node
            )


    output_file = os.path.join(
        OUTPUT_DIR,
        file
    )


    write_file(
        output_file,
        str(soup)
    )

    print(
        "Translated:",
        file
    )


print("Inference complete")