import importlib
import pkgutil

import anki_client
import cards
from cards.base import CardGenerator


def discover_generators():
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
                yield attr


def main():
    anki_client.check_connection()
    for cls in discover_generators():
        cls().generate()


if __name__ == '__main__':
    main()
