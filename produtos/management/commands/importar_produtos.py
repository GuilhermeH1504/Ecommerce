import json
import os
from django.core.management.base import BaseCommand
from produtos.models import Produto


class Command(BaseCommand):

    help = "Importa produtos de um arquivo JSON"

    def handle(self, *args, **options):
        caminho = r'C:\integracao\produtos.json'

        if not os.path.exists(caminho):
            self.stdout.write(self.style.ERROR(f"Arquivo '{caminho}' não encontrado."))
            return

        with open(caminho, 'r', encoding='utf-8') as f:
            produtos = json.load(f)
        criados = 0
        atualizados = 0

        for item in produtos:
            produto, created = Produto.objects.update_or_create(
                id_abl=item['idProduto'],
                defaults={
                    'codigo': item['codigo'],
                    'descricao': item['descricao'],
                    'ncm': item['ncm'],
                    'unidade': item['unidade'],
                    'preco_unit': item['precoUnit'],
                    'aliq_icms': item['aliqIcms'],
                    'ativo': True,
                }
            )
            if created:
                criados += 1    
            else:
                atualizados += 1
        self.stdout.write(self.style.SUCCESS(f"Importação concluída. Produtos criados: {criados}, Produtos atualizados: {atualizados}"))


