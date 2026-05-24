from dataclasses import dataclass, field
from typing import Iterator

import anki_client


@dataclass
class CardModel:
    name: str
    fields: list
    templates: list
    css: str = ''


class CardGenerator:
    """Base class for a single deck/model worth of cards.

    Subclasses set deck_name, model, base_tags as class attributes,
    and implement items() to yield (stable_id, fields_dict) per note.
    """

    deck_name: str
    model: CardModel
    base_tags: list = []

    def items(self) -> Iterator:
        raise NotImplementedError

    def label(self, stable_id: str, fields: dict) -> str:
        """Per-line console label. Override for nicer logging."""
        return stable_id

    def generate(self):
        print(f'\n== {self.deck_name} ==')
        anki_client.create_deck(self.deck_name)
        anki_client.ensure_model(
            self.model.name,
            self.model.fields,
            self.model.templates,
            self.model.css,
        )

        counts = {'added': 0, 'updated': 0, 'unchanged': 0}
        symbols = {'added': '+', 'updated': '~', 'unchanged': '='}

        for stable_id, fields in self.items():
            status = anki_client.upsert_note(
                deck=self.deck_name,
                model=self.model.name,
                stable_id=stable_id,
                fields=fields,
                base_tags=self.base_tags,
            )
            counts[status] += 1
            print(f'  {symbols[status]} {self.label(stable_id, fields)}')

        print(
            f'Done. Added {counts["added"]}, '
            f'updated {counts["updated"]}, '
            f'unchanged {counts["unchanged"]}.'
        )
