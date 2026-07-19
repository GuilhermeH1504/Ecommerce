import json

from django.core.management.base import BaseCommand

from pedidos.models import Pedidos


class Command(BaseCommand):

    help = "Exporta pedidos para um arquivo JSON que o ABL le"

    def handle(self, *args, **options):
        pass
