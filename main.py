import os

def find_files(directory, extensions=('.ts', '.tsx')):
    found_files = []
    # Percorre todos os diretórios e subdiretórios
    for root, _, files in os.walk(directory):
        for file in files:
            # Verifica se o arquivo termina com uma das extensões desejadas
            if file.endswith(extensions):
                full_path = os.path.join(root, file)
                found_files.append(full_path)
    return found_files

# Exemplo de uso:
directory_to_search = '/path/to/your/folder'  # Altere este caminho para a pasta desejada
files = find_files(directory_to_search)

# Imprime os caminhos dos arquivos encontrados
for file in files:
    print(file)
