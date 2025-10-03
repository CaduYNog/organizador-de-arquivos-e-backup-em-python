from pathlib import Path
import shutil

pasta_atual = Path(__file__).parent
pasta_a_ser_organizada = pasta_atual / 'arquivos_para_organizar'
pasta_organizada = pasta_atual / 'organizada'
pasta_organizada.mkdir(exist_ok=True)
pasta_backup = pasta_atual / 'backup'
pasta_backup.mkdir(exist_ok=True)
    
arquivos = list(pasta_a_ser_organizada.iterdir())
for arquivo in arquivos: 
   extensao = arquivo.suffix[1:]
   pasta_arquivos_extensao = pasta_organizada / extensao 
   pasta_arquivos_extensao.mkdir(exist_ok=True) 
   shutil.copy(arquivo, pasta_arquivos_extensao / arquivo.name)

backup_zip_destino = pasta_backup / 'backup_organizado'
shutil.make_archive(str(backup_zip_destino), 'zip', pasta_organizada)