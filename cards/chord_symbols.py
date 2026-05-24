from cards.base import CardGenerator, CardModel
from content import CHORD_QUALITIES

ROOT = 'C'

CARD_CSS = (
    '.card { font-family: sans-serif; font-size: 22px; '
    'text-align: center; color: #222; background: #fafafa; }'
    '.quality { color: #888; font-style: italic; font-size: 18px; }'
)


def _slug(suffix: str) -> str:
    s = suffix.replace('#', '_sharp').replace('b', '_flat')
    return s or 'maj'


class ChordSymbolCards(CardGenerator):
    deck_name = 'Music Theory::Chord Symbols'
    model = CardModel(
        name='Music Theory - Chord Symbols',
        fields=['Question', 'Answer', 'Symbol', 'Quality'],
        templates=[{
            'Name': 'Identify',
            'Front': '{{Question}}',
            'Back': '{{Question}}<hr id="answer">{{Answer}}',
        }],
        css=CARD_CSS,
    )
    base_tags = ['music-theory', 'chord-symbols']

    def items(self):
        for suffix, name, intervals in CHORD_QUALITIES:
            symbol = f'{ROOT}{suffix}'
            yield (
                f'chord-{_slug(suffix)}',
                {
                    'Question': f'What intervals make up the chord <b>{symbol}</b>?',
                    'Answer': (
                        f'{", ".join(intervals)}'
                        f'<br><span class="quality">({name})</span>'
                    ),
                    'Symbol': symbol,
                    'Quality': name,
                },
            )

    def label(self, stable_id, fields):
        return f'{fields["Symbol"]:>8}  ->  {fields["Quality"]}'
