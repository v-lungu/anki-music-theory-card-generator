# (music21_tonic, display_name)
# music21 uses '-' for flat; we display 'b'.
MAJOR_KEYS = [
    ('C',  'C'),
    # Sharp side of the circle of fifths
    ('G',  'G'),
    ('D',  'D'),
    ('A',  'A'),
    ('E',  'E'),
    ('B',  'B'),
    ('F#', 'F#'),
    ('C#', 'C#'),
    # Flat side of the circle of fifths
    ('F',  'F'),
    ('B-', 'Bb'),
    ('E-', 'Eb'),
    ('A-', 'Ab'),
    ('D-', 'Db'),
    ('G-', 'Gb'),
    ('C-', 'Cb'),
]

# Standard 12-position circle of fifths, clockwise from C.
# Sharps on the right half of the circle, flats on the left.
CIRCLE_OF_FIFTHS = [
    'C', 'G', 'D', 'A', 'E', 'B', 'F#', 'Db', 'Ab', 'Eb', 'Bb', 'F',
]

# (suffix, full quality name, intervals above the root, low to high)
CHORD_QUALITIES = [
    # Triads
    ('',     'major triad',         ['major 3rd', 'perfect 5th']),
    ('m',    'minor triad',         ['minor 3rd', 'perfect 5th']),
    ('dim',  'diminished triad',    ['minor 3rd', 'diminished 5th']),
    ('aug',  'augmented triad',     ['major 3rd', 'augmented 5th']),
    ('sus2', 'suspended 2nd',       ['major 2nd', 'perfect 5th']),
    ('sus4', 'suspended 4th',       ['perfect 4th', 'perfect 5th']),
    # 7ths
    ('maj7', 'major 7th',           ['major 3rd', 'perfect 5th', 'major 7th']),
    ('m7',   'minor 7th',           ['minor 3rd', 'perfect 5th', 'minor 7th']),
    ('7',    'dominant 7th',        ['major 3rd', 'perfect 5th', 'minor 7th']),
    ('dim7', 'diminished 7th',      ['minor 3rd', 'diminished 5th', 'diminished 7th']),
    ('m7b5', 'half-diminished 7th', ['minor 3rd', 'diminished 5th', 'minor 7th']),
    # Extensions
    ('6',    'major 6th',           ['major 3rd', 'perfect 5th', 'major 6th']),
    ('m6',   'minor 6th',           ['minor 3rd', 'perfect 5th', 'major 6th']),
    ('9',    'dominant 9th',        ['major 3rd', 'perfect 5th', 'minor 7th', 'major 9th']),
    ('maj9', 'major 9th',           ['major 3rd', 'perfect 5th', 'major 7th', 'major 9th']),
    ('m9',   'minor 9th',           ['minor 3rd', 'perfect 5th', 'minor 7th', 'major 9th']),
    ('add9', 'major add9',          ['major 3rd', 'perfect 5th', 'major 9th']),
]
