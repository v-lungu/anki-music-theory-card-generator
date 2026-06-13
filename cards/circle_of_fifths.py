from cards.base import CardGenerator, CardModel
from content import CIRCLE_OF_FIFTHS
from music import interval_above

CARD_CSS = (
    '.card { font-family: sans-serif; font-size: 24px; '
    'text-align: center; color: #222; background: #fafafa; }'
)


def _slug(display: str) -> str:
    return display.replace('#', '_sharp').replace('b', '_flat')


class CircleOfFifthsCards(CardGenerator):
    deck_name = 'Music Theory::Circle of Fifths'
    model = CardModel(
        name='Music Theory - Circle of Fifths',
        fields=['Question', 'Answer', 'Note', 'Direction'],
        templates=[{
            'Name': 'Adjacent',
            'Front': '{{Question}}',
            'Back': '{{Question}}<hr id="answer">{{Answer}}',
        }],
        css=CARD_CSS,
    )
    base_tags = ['music-theory', 'circle-of-fifths']

    def items(self):
        n = len(CIRCLE_OF_FIFTHS)
        for i, note in enumerate(CIRCLE_OF_FIFTHS):
            prev_note = CIRCLE_OF_FIFTHS[(i - 1) % n]
            next_note = CIRCLE_OF_FIFTHS[(i + 1) % n]
            yield (
                f'cof-adjacent-{_slug(note)}',
                {
                    'Question': (
                        f'What notes are adjacent to <b>{note}</b> '
                        f'in the circle of fifths?'
                    ),
                    'Answer': f'<b>{prev_note}</b> &larr; {note} &rarr; <b>{next_note}</b>',
                    'Note': note,
                    'Direction': 'adjacent',
                },
            )

        for major in CIRCLE_OF_FIFTHS:
            minor = interval_above(major, 'M6')
            yield (
                f'cof-rel-minor-{_slug(major)}',
                {
                    'Question': f'What is the relative minor of <b>{major} major</b>?',
                    'Answer': f'<b>{minor} minor</b>',
                    'Note': major,
                    'Direction': 'major->minor',
                },
            )
            yield (
                f'cof-rel-major-{_slug(minor)}',
                {
                    'Question': f'What is the relative major of <b>{minor} minor</b>?',
                    'Answer': f'<b>{major} major</b>',
                    'Note': minor,
                    'Direction': 'minor->major',
                },
            )

    def label(self, stable_id, fields):
        if fields.get('Direction') == 'adjacent':
            note = fields['Note']
            i = CIRCLE_OF_FIFTHS.index(note)
            n = len(CIRCLE_OF_FIFTHS)
            prev_note = CIRCLE_OF_FIFTHS[(i - 1) % n]
            next_note = CIRCLE_OF_FIFTHS[(i + 1) % n]
            return f'{prev_note:>3}  <-  {note:>3}  ->  {next_note:>3}'
        answer = fields['Answer'].replace('<b>', '').replace('</b>', '')
        return f'{fields["Direction"]:>14}  {fields["Note"]:>3}  ->  {answer}'
