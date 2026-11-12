import os
import sys

from build_domain1 import get_domain1_notes, get_domain1_flashcards
from build_domain2 import get_domain2_notes, get_domain2_flashcards
from build_domain3 import get_domain3_notes, get_domain3_flashcards
from build_domain4 import get_domain4_notes, get_domain4_flashcards
from build_domain5 import get_domain5_notes, get_domain5_flashcards
from build_reference import (
    get_reference_notes,
    get_ports_flashcards,
    get_acronyms_flashcards,
    get_formulas_flashcards,
)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def sanitize_tsv_field(text: str) -> str:
    # Replace any real tabs with spaces to avoid breaking TSV columns
    cleaned = text.replace("\t", "    ")
    # Replace real newlines with <br> if any remain
    cleaned = cleaned.replace("\r\n", "<br>").replace("\n", "<br>").replace("\r", "<br>")
    return cleaned

def write_tsv_file(filepath: str, cards: list):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        # Anki auto-configuration headers
        f.write("#separator:tab\n")
        f.write("#html:true\n")
        f.write("#tags column:3\n")
        for front, back, tags in cards:
            f_clean = sanitize_tsv_field(front)
            b_clean = sanitize_tsv_field(back)
            t_clean = sanitize_tsv_field(tags)
            f.write(f"{f_clean}\t{b_clean}\t{t_clean}\n")

def main():
    print(f"Building CompTIA Security+ SY0-701 Obsidian Vault and Anki Decks in {BASE_DIR}...")
    
    # 1. Gather all notes
    all_notes = {}
    all_notes.update(get_domain1_notes())
    all_notes.update(get_domain2_notes())
    all_notes.update(get_domain3_notes())
    all_notes.update(get_domain4_notes())
    all_notes.update(get_domain5_notes())
    all_notes.update(get_reference_notes())
    
    # Write notes to files
    notes_written = 0
    for rel_path, content in all_notes.items():
        full_path = os.path.join(BASE_DIR, rel_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
        notes_written += 1
    print(f"Successfully generated {notes_written} Obsidian study notes.")

    # 2. Gather all flashcards
    d1_cards = get_domain1_flashcards()
    d2_cards = get_domain2_flashcards()
    d3_cards = get_domain3_flashcards()
    d4_cards = get_domain4_flashcards()
    d5_cards = get_domain5_flashcards()
    ports_cards = get_ports_flashcards()
    acronyms_cards = get_acronyms_flashcards()
    formulas_cards = get_formulas_flashcards()
    
    master_cards = (
        d1_cards
        + d2_cards
        + d3_cards
        + d4_cards
        + d5_cards
        + ports_cards
        + acronyms_cards
        + formulas_cards
    )
    
    anki_dir = os.path.join(BASE_DIR, "Anki Decks")
    
    decks = {
        "CompTIA_Security_Plus_SY0-701_Master_Deck.tsv": master_cards,
        "Domain_1_General_Security_Concepts.tsv": d1_cards,
        "Domain_2_Threats_Vulnerabilities_and_Mitigations.tsv": d2_cards,
        "Domain_3_Security_Architecture.tsv": d3_cards,
        "Domain_4_Security_Operations.tsv": d4_cards,
        "Domain_5_Security_Program_Management_and_Oversight.tsv": d5_cards,
        "Common_Ports_and_Protocols.tsv": ports_cards,
        "Acronyms_and_Definitions.tsv": acronyms_cards,
        "Exam_Formulas_and_Calculations.tsv": formulas_cards,
    }
    
    for filename, cards in decks.items():
        deck_path = os.path.join(anki_dir, filename)
        write_tsv_file(deck_path, cards)
        print(f"Wrote {len(cards):3d} cards to {filename}")
        
    print(f"\nAll tasks complete! Total Master Deck Cards: {len(master_cards)}")
    
    # Run 20-day builder to generate daily study notes and daily TSVs
    import build_20_days
    build_20_days.main()

if __name__ == "__main__":
    main()

