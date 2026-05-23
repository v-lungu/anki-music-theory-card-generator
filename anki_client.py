import json
import urllib.error
import urllib.request

ANKI_CONNECT_URL = 'http://127.0.0.1:8765'
EXPECTED_API_VERSION = 6


def invoke(action: str, **params):
    payload = json.dumps({
        'action': action,
        'version': 6,
        'params': params,
    }).encode('utf-8')
    req = urllib.request.Request(ANKI_CONNECT_URL, payload)
    response = json.loads(urllib.request.urlopen(req).read())
    if response.get('error') is not None:
        raise RuntimeError(response['error'])
    return response['result']


def check_connection():
    """Verify Anki is running with AnkiConnect reachable. Raises with guidance on failure."""
    try:
        version = invoke('version')
    except urllib.error.URLError as e:
        raise SystemExit(
            f'Could not reach AnkiConnect at {ANKI_CONNECT_URL}.\n'
            f'  - Is Anki desktop running?\n'
            f'  - Is the AnkiConnect add-on installed (code 2055492159)?\n'
            f'  (underlying error: {e.reason})'
        )
    if version < EXPECTED_API_VERSION:
        raise SystemExit(
            f'AnkiConnect API version {version} is older than expected '
            f'({EXPECTED_API_VERSION}). Please update the add-on.'
        )


def create_deck(name: str):
    return invoke('createDeck', deck=name)


def model_names():
    return invoke('modelNames')


def create_model(model_name: str, fields, card_templates, css: str = ''):
    return invoke(
        'createModel',
        modelName=model_name,
        inOrderFields=fields,
        cardTemplates=card_templates,
        css=css,
    )


def add_note(deck: str, model: str, fields: dict, tags, allow_duplicate: bool = True):
    return invoke('addNote', note={
        'deckName': deck,
        'modelName': model,
        'fields': fields,
        'tags': tags,
        'options': {'allowDuplicate': allow_duplicate},
    })


def find_notes(query: str):
    return invoke('findNotes', query=query)


def notes_info(note_ids):
    return invoke('notesInfo', notes=note_ids)


def update_note_fields(note_id: int, fields: dict):
    return invoke('updateNoteFields', note={'id': note_id, 'fields': fields})


def store_media_file(filename: str, path: str):
    return invoke('storeMediaFile', filename=filename, path=path)


def ensure_model(model_name: str, fields, templates, css: str = ''):
    if model_name in model_names():
        return
    create_model(model_name, fields, templates, css)


def upsert_note(deck: str, model: str, stable_id: str, fields: dict, base_tags) -> str:
    """Create or update a note keyed by a stable-id tag.

    Returns 'added', 'updated', or 'unchanged'.
    """
    sid_tag = f'id::{stable_id}'
    tags = list(base_tags) + [sid_tag]

    existing = find_notes(f'tag:{sid_tag}')
    if not existing:
        add_note(deck=deck, model=model, fields=fields, tags=tags)
        return 'added'

    note_id = existing[0]
    info = notes_info([note_id])[0]
    current = {name: f['value'] for name, f in info['fields'].items()}
    if all(current.get(k) == v for k, v in fields.items()):
        return 'unchanged'
    update_note_fields(note_id, fields)
    return 'updated'
