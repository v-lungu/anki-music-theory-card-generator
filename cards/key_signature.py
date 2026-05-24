import os

from music21 import key as m21key

import anki_client
from cards.base import CardGenerator, CardModel
from content import MAJOR_KEYS
from music import render_key_signature_png

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDIA_DIR = os.path.join(PROJECT_ROOT, 'media')

CARD_CSS = (
    '.card { font-family: sans-serif; font-size: 22px; '
    'text-align: center; color: #222; background: #fafafa; }'
    'img { max-width: 400px; }'
)


def _slug(display: str) -> str:
    return display.replace('#', '_sharp').replace('b', '_flat')


class KeySignatureCards(CardGenerator):
    deck_name = 'Music Theory::Key Signature Recognition'
    model = CardModel(
        name='Music Theory - Key Signature',
        fields=['Image', 'Answer', 'Key'],
        templates=[{
            'Name': 'Identify',
            'Front': 'What major key is shown here?<br><br><img src="{{Image}}">',
            'Back': '{{FrontSide}}<hr id="answer">{{Answer}}',
        }],
        css=CARD_CSS,
    )
    base_tags = ['music-theory', 'key-signature', 'major-scale']

    def items(self):
        os.makedirs(MEDIA_DIR, exist_ok=True)
        for tonic, display in MAJOR_KEYS:
            slug = _slug(display)
            filename = f'keysig-major-{slug}.png'
            local_path = os.path.join(MEDIA_DIR, filename)

            sharps = m21key.Key(tonic).sharps
            render_key_signature_png(sharps, local_path)
            anki_client.store_media_file(filename, os.path.abspath(local_path))

            yield (
                f'keysig-major-{slug}',
                {
                    'Image': filename,
                    'Answer': f'{display} major',
                    'Key': display,
                },
            )

    def label(self, stable_id, fields):
        return f'{fields["Key"]:>3} major  (image: {fields["Image"]})'
