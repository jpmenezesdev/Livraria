import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "projeto.settings")

import django

django.setup()

from django.core.management import call_command
from livraria.models import Livro


def main():
    call_command("migrate", interactive=False)
    call_command("collectstatic", interactive=False, clear=True)
    if not Livro.objects.exists():
        call_command("loaddata", "catalogo_inicial")


if __name__ == "__main__":
    main()
