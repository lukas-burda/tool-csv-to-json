import csv 
import json 
import os
import glob
import argparse
import sys
from pathlib import Path

def csv_to_json(csvFilePath, jsonFilePath):
    """Converte um arquivo CSV para JSON"""
    jsonArray = []
      
    try:
        #read csv file
        with open(csvFilePath, encoding='utf-8') as csvf: 
            #load csv file data using csv library's dictionary reader
            csvReader = csv.DictReader(csvf) 

            #convert each csv row into python dict
            for row in csvReader: 
                #add this python dict to json array
                jsonArray.append(row)
      
        #convert python jsonArray to JSON String and write to file
        with open(jsonFilePath, 'w', encoding='utf-8') as jsonf: 
            jsonString = json.dumps(jsonArray, indent=4, ensure_ascii=False)
            jsonf.write(jsonString)
            
        print(f"✅ Convertido: {csvFilePath} -> {jsonFilePath}")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao converter {csvFilePath}: {str(e)}")
        return False

def process_multiple_csvs(csv_files, output_dir=None):
    """Processa múltiplos arquivos CSV"""
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    
    success_count = 0
    total_count = len(csv_files)
    
    for csv_file in csv_files:
        # Gera o nome do arquivo JSON
        csv_path = Path(csv_file)
        json_filename = csv_path.stem + '.json'
        
        if output_dir:
            json_file = os.path.join(output_dir, json_filename)
        else:
            json_file = csv_path.parent / json_filename
        
        if csv_to_json(csv_file, json_file):
            success_count += 1
    
    print(f"\n📊 Resumo: {success_count}/{total_count} arquivos convertidos com sucesso!")
    return success_count, total_count

def process_folder_csvs(folder_path, output_dir=None):
    """Processa todos os arquivos CSV de uma pasta"""
    csv_files = glob.glob(os.path.join(folder_path, "*.csv"))
    
    if not csv_files:
        print(f"❌ Nenhum arquivo CSV encontrado na pasta: {folder_path}")
        return 0, 0
    
    print(f"📁 Encontrados {len(csv_files)} arquivos CSV na pasta: {folder_path}")
    return process_multiple_csvs(csv_files, output_dir)

def main():
    """Função principal que processa argumentos da linha de comando"""
    parser = argparse.ArgumentParser(
        description='Converte arquivos CSV para JSON',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:

  # Converter um arquivo específico
  python csv-to-json.py arquivo.csv

  # Converter todos os CSVs de uma pasta
  python csv-to-json.py --folder pasta_com_csvs

  # Converter com pasta de saída específica
  python csv-to-json.py --folder pasta_csvs --output pasta_json

  # Converter arquivo específico com nome de saída customizado
  python csv-to-json.py arquivo.csv --output arquivo_customizado.json

  # Converter todos os CSVs da pasta atual
  python csv-to-json.py --folder .
        """
    )
    
    # Grupo mutuamente exclusivo para arquivo ou pasta
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('file', nargs='?', help='Caminho para um arquivo CSV específico')
    group.add_argument('--folder', '-f', help='Caminho para uma pasta contendo arquivos CSV')
    
    parser.add_argument('--output', '-o', help='Pasta de saída para os arquivos JSON (opcional)')
    parser.add_argument('--verbose', '-v', action='store_true', help='Mostrar informações detalhadas')
    
    args = parser.parse_args()
    
    if args.verbose:
        print("🚀 Iniciando conversão CSV para JSON...")
        print(f"📁 Diretório atual: {os.getcwd()}")
    
    success_count = 0
    total_count = 0
    
    if args.file:
        # Processar arquivo específico
        if not os.path.exists(args.file):
            print(f"❌ Erro: Arquivo '{args.file}' não encontrado!")
            sys.exit(1)
        
        if not args.file.lower().endswith('.csv'):
            print(f"❌ Erro: '{args.file}' não é um arquivo CSV!")
            sys.exit(1)
        
        # Determinar arquivo de saída
        if args.output:
            if args.output.endswith('.json'):
                # Nome específico de arquivo
                json_file = args.output
            else:
                # Pasta de saída
                os.makedirs(args.output, exist_ok=True)
                csv_path = Path(args.file)
                json_file = os.path.join(args.output, csv_path.stem + '.json')
        else:
            # Mesma pasta do CSV
            csv_path = Path(args.file)
            json_file = csv_path.parent / (csv_path.stem + '.json')
        
        print(f"📄 Convertendo: {args.file}")
        if csv_to_json(args.file, json_file):
            success_count = 1
            total_count = 1
        else:
            total_count = 1
    
    elif args.folder:
        # Processar pasta
        if not os.path.exists(args.folder):
            print(f"❌ Erro: Pasta '{args.folder}' não encontrada!")
            sys.exit(1)
        
        if not os.path.isdir(args.folder):
            print(f"❌ Erro: '{args.folder}' não é uma pasta!")
            sys.exit(1)
        
        success_count, total_count = process_folder_csvs(args.folder, args.output)
    
    # Resumo final
    if total_count > 0:
        if success_count == total_count:
            print(f"\n🎉 Sucesso! Todos os {total_count} arquivos foram convertidos!")
        else:
            print(f"\n⚠️  {success_count}/{total_count} arquivos convertidos com sucesso.")
    else:
        print("\n❌ Nenhum arquivo foi processado.")
        sys.exit(1)

if __name__ == "__main__":
    main()
