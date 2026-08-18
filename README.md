# hgb-citation-analyzer
A Python tool to extract and analyze legal code citations from study texts.
# Legal Reference and Citation Extractor (Python)

A simple Python script designed to parse legal study notes and exercises (such as German HGB, BGB, GmbHG, and AktG codes), extract paragraph citations using regular expressions, and calculate their frequencies.

## Features
* **Regex Parsing:** Automatically extracts complex legal citations (e.g., § 22, 24 HGB, § 434 BGB) from raw text files.
* **Frequency Counting:** Uses Python's `collections.Counter` to track how often specific legal paragraphs appear.
* **Structured Grouping:** Groups citations by law codes (`defaultdict`) and sorts them numerically.
