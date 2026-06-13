import importlib
import pkgutil
import sys

import anki_client
import cards
from cards.base import CardGenerator


def discover_generators():
    """Yield (module_name, generator_class) for every CardGenerator subclass."""
    for _, name, _ in pkgutil.iter_modules(cards.__path__):
        if name == 'base':
            continue
        module = importlib.import_module(f'cards.{name}')
        for attr in vars(module).values():
            if (
                isinstance(attr, type)
                and issubclass(attr, CardGenerator)
                and attr is not CardGenerator
            ):
                yield name, attr


def main(filters=None):
    anki_client.check_connection()
    found = list(discover_generators())
    if filters:
        wanted = set(filters)
        selected = [(n, c) for n, c in found if n in wanted]
        missing = wanted - {n for n, _ in selected}
        if missing:
            available = ', '.join(sorted(n for n, _ in found))
            raise SystemExit(
                f'Unknown generator(s): {", ".join(sorted(missing))}\n'
                f'Available: {available}'
            )
    else:
        selected = found
    for _, cls in selected:
        cls().generate()


if __name__ == '__main__':
    main(sys.argv[1:] or None)
