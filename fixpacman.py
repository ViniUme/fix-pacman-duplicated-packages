import os

# Caminho do banco de dados do pacman
db_path = "/var/lib/pacman/local/"

# Lista para armazenar os pacotes únicos
unique_packages = set()

# Percorre as pastas dentro do banco de dados
for package in os.listdir(db_path):
    package_path = os.path.join(db_path, package)

    # Se for um diretório e já existir no conjunto, remove
    if os.path.isdir(package_path):
        package_name = package.split("-")[0]  # Obtém o nome do pacote sem a versão
        
        if package_name in unique_packages:
            print(f"Removendo duplicata: {package}")
            os.system(f"sudo rm -rf {package_path}")
        else:
            unique_packages.add(package_name)

print("Processo concluído!")