from cards.base import CardGenerator, CardModel
from content import MAJOR_KEYS
from music import describe_accidentals

CARD_CSS = (
    '.card { font-family: sans-serif; font-size: 22px; '
    'text-align: center; color: #222; background: #fafafa; }'
)


def _slug(display: str) -> str:
    return display.replace('#', '_sharp').replace('b', '_flat')


class AccidentalsCards(CardGenerator):
    deck_name = 'Music Theory::Major Scale Accidentals'
    model = CardModel(
        name='Music Theory - Accidentals',
        fields=['Question', 'Answer', 'Key'],
        templates=[{
            'Name': 'Recall',
            'Front': '{{Question}}',
            'Back': '{{Question}}<hr id="answer">{{Answer}}',
        }],
        css=CARD_CSS,
    )
    base_tags = ['music-theory', 'accidentals', 'major-scale']

    def items(self):
        for tonic, display in MAJOR_KEYS:
            yield (
                f'accidentals-major-{_slug(display)}',
                {
                    'Question': f'What are the accidentals of the {display} major scale?',
                    'Answer': describe_accidentals(tonic),
                    'Key': display,
                },
            )

    def label(self, stable_id, fields):
        return f'{fields["Key"]:>3} major  ->  {fields["Answer"]}'
