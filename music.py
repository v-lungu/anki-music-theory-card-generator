import os

from music21 import clef, key, note, pitch, stream


def _pretty(p: pitch.Pitch) -> str:
    return p.name.replace('-', 'b')


def describe_accidentals(tonic: str) -> str:
    """Return a 'count + list' description of a major key's accidentals.

    Examples:
        'C'  -> 'None'
        'D'  -> '2 sharps (F#, C#)'
        'B-' -> '2 flats (Bb, Eb)'
        'F'  -> '1 flat (Bb)'
    """
    k = key.Key(tonic)
    n = k.sharps
    if n == 0:
        return 'None'
    altered = ', '.join(_pretty(p) for p in k.alteredPitches)
    count = abs(n)
    noun = ('sharp' if n > 0 else 'flat') + ('' if count == 1 else 's')
    return f'{count} {noun} ({altered})'


def render_key_signature_png(sharps: int, output_path: str) -> str:
    """Render a key signature on a treble staff to PNG via MuseScore.

    Cached: if output_path already exists, skip re-render.
    Normalizes MuseScore's '-1' page suffix back to the requested filename.
    """
    if os.path.exists(output_path):
        return output_path

    os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)

    m = stream.Measure()
    m.append(clef.TrebleClef())
    m.append(key.KeySignature(sharps))
    rest = note.Rest(quarterLength=4)
    rest.style.hideObjectOnPrint = True
    m.append(rest)
    s = stream.Stream()
    s.append(m)

    written = str(s.write('musicxml.png', fp=output_path))

    if not os.path.exists(output_path):
        base, ext = os.path.splitext(output_path)
        for candidate in (f'{base}-1{ext}', written):
            if os.path.exists(candidate):
                os.replace(candidate, output_path)
                break

    return output_path
