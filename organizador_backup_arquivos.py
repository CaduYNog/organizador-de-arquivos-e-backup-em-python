from pathlib import Path
import shutil

"""
Script para organizar arquivos por extensão e criar backup compactado.

Pasta de origem: 'arquivos_para_organizar'
Pasta organizada: 'organizada'
Backup: 'backup/backup_organizado.zip'
"""

# Pasta onde o programa está
pasta_atual = Path(__file__).parent
# Pasta com a lista de arquivos que serão organizados
pasta_a_ser_organizada = pasta_atual / 'arquivos_para_organizar'
# Cria a pasta onde os arquivos estarão organizados por extensão
pasta_organizada = pasta_atual / 'organizada'
pasta_organizada.mkdir(exist_ok=True)
# Cria a pasta que armazenará o backup compactado
pasta_backup = pasta_atual / 'backup'
pasta_backup.mkdir(exist_ok=True)

# Lista todos os arquivos da pasta que deverá ser organizada
arquivos = list(pasta_a_ser_organizada.iterdir())
# Laço que organiza os arquivos por extensão em suas respectivas subpastas
for arquivo in arquivos: 
   extensao = arquivo.suffix[1:]
   pasta_arquivos_extensao = pasta_organizada / extensao 
   pasta_arquivos_extensao.mkdir(exist_ok=True) 
   shutil.copy(arquivo, pasta_arquivos_extensao / arquivo.name)

# Caminho destino e nome do arquivo compactado do backup
backup_zip_destino = pasta_backup / 'backup_organizado'
# Cria o arquivo ZIP da pasta 'organizada' dentro da pasta 'backup'
shutil.make_archive(str(backup_zip_destino), 'zip', pasta_organizada)
