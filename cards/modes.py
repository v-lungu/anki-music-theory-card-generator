from cards.base import CardGenerator, CardModel
from content import MODES

CARD_CSS = (
    '.card { font-family: sans-serif; font-size: 22px; '
    'text-align: center; color: #222; background: #fafafa; }'
)


def _slug(text: str) -> str:
    return (
        text.replace('♯', '_sharp')
            .replace('♭', '_flat')
            .replace('#', '_sharp')
            .replace(' ', '_')
    )


class ModesCards(CardGenerator):
    deck_name = 'Music Theory::Modes'
    model = CardModel(
        name='Music Theory - Modes',
        fields=['Question', 'Answer', 'Mode', 'Kind'],
        templates=[{
            'Name': 'Recall',
            'Front': '{{Question}}',
            'Back': '{{Question}}<hr id="answer">{{Answer}}',
        }],
        css=CARD_CSS,
    )
    base_tags = ['music-theory', 'modes']

    def items(self):
        for mode, chord, accidentals in MODES:
            yield (
                f'mode-to-chord-{mode}',
                {
                    'Question': (
                        f'What is the characteristic chord of the '
                        f'<b>{mode}</b> mode?'
                    ),
                    'Answer': chord,
                    'Mode': mode,
                    'Kind': 'mode->chord',
                },
            )
            yield (
                f'chord-to-mode-{_slug(chord)}',
                {
                    'Question': (
                        f'Which mode has <b>{chord}</b> as its '
                        f'characteristic chord?'
                    ),
                    'Answer': mode,
                    'Mode': mode,
                    'Kind': 'chord->mode',
                },
            )
            yield (
                f'mode-accidentals-{mode}',
                {
                    'Question': (
                        f'What are the accidentals of <b>{mode}</b> '
                        f'(vs. the parallel major scale)?'
                    ),
                    'Answer': accidentals,
                    'Mode': mode,
                    'Kind': 'mode->accidentals',
                },
            )

    def label(self, stable_id, fields):
        answer = fields['Answer'].replace('♯', '#').replace('♭', 'b')
        return f'{fields["Kind"]:>18}  {fields["Mode"]:>10}  ->  {answer}'
