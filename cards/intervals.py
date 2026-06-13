from cards.base import CardGenerator, CardModel
from content import CIRCLE_OF_FIFTHS, INTERVALS
from music import interval_above

CARD_CSS = (
    '.card { font-family: sans-serif; font-size: 22px; '
    'text-align: center; color: #222; background: #fafafa; }'
)


def _slug(display: str) -> str:
    return display.replace('#', '_sharp').replace('b', '_flat')


class IntervalsCards(CardGenerator):
    deck_name = 'Music Theory::Intervals From Tonic'
    model = CardModel(
        name='Music Theory - Intervals From Tonic',
        fields=['Question', 'Answer', 'Key', 'Interval'],
        templates=[{
            'Name': 'Recall',
            'Front': '{{Question}}',
            'Back': '{{Question}}<hr id="answer">{{Answer}}',
        }],
        css=CARD_CSS,
    )
    base_tags = ['music-theory', 'intervals', 'major-scale']

    def items(self):
        for tonic in CIRCLE_OF_FIFTHS:
            for code, name in INTERVALS:
                answer = interval_above(tonic, code)
                yield (
                    f'interval-major-{_slug(tonic)}-{code}',
                    {
                        'Question': (
                            f'In <b>{tonic} major</b>, what note is a '
                            f'<b>{name}</b> above the tonic?'
                        ),
                        'Answer': answer,
                        'Key': tonic,
                        'Interval': name,
                    },
                )

    def label(self, stable_id, fields):
        return (
            f'{fields["Key"]:>3} major  {fields["Interval"]:>12}'
            f'  ->  {fields["Answer"]}'
        )
