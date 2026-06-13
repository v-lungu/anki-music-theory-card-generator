from cards.base import CardGenerator, CardModel
from content import CIRCLE_OF_FIFTHS
from music import interval_above

CARD_CSS = (
    '.card { font-family: sans-serif; font-size: 22px; '
    'text-align: center; color: #222; background: #fafafa; }'
    '.quality { color: #888; font-style: italic; font-size: 18px; }'
)

# (suffix, full quality name, intervals above the root as music21 codes)
CHORDS = [
    ('maj7', 'major 7th',    ['M3', 'P5', 'M7']),
    ('m7',   'minor 7th',    ['m3', 'P5', 'm7']),
    ('7',    'dominant 7th', ['M3', 'P5', 'm7']),
]


def _slug(display: str) -> str:
    return display.replace('#', '_sharp').replace('b', '_flat')


class SeventhChordNoteCards(CardGenerator):
    deck_name = 'Music Theory::Seventh Chord Notes'
    model = CardModel(
        name='Music Theory - Seventh Chord Notes',
        fields=['Question', 'Answer', 'Symbol', 'Quality'],
        templates=[{
            'Name': 'Recall',
            'Front': '{{Question}}',
            'Back': '{{Question}}<hr id="answer">{{Answer}}',
        }],
        css=CARD_CSS,
    )
    base_tags = ['music-theory', 'chord-notes', 'sevenths']

    def items(self):
        for root in CIRCLE_OF_FIFTHS:
            for suffix, name, codes in CHORDS:
                symbol = f'{root}{suffix}'
                notes = [root] + [interval_above(root, c) for c in codes]
                yield (
                    f'chord-notes-{_slug(root)}-{suffix}',
                    {
                        'Question': f'What are the notes of <b>{symbol}</b>?',
                        'Answer': (
                            f'{", ".join(notes)}'
                            f'<br><span class="quality">({name})</span>'
                        ),
                        'Symbol': symbol,
                        'Quality': name,
                    },
                )

    def label(self, stable_id, fields):
        notes = fields['Answer'].split('<br>')[0]
        return f'{fields["Symbol"]:>7}  ->  {notes}'
