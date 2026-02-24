import logging

class PackageManager:
    """Gerencia a instalação e remoção de pacotes no Linux (Debian/Ubuntu)."""
    def __init__(self, ssh_client):
        self.ssh = ssh_client
        self.logger = logging.getLogger("InfraAutomation.Package")

    def install_package(self, package_name):
        """Instala um pacote no sistema remoto."""
        self.logger.info(f"Instalando pacote {package_name} em {self.ssh.host}")
        
        # Atualiza o cache do apt antes de instalar
        self.ssh.execute("apt-get update", sudo=True)
        
        command = f"apt-get install -y {package_name}"
        result = self.ssh.execute(command, sudo=True)
        
        if result and result['status'] == 0:
            self.logger.info(f"Pacote {package_name} instalado com sucesso.")
            return True
        else:
            self.logger.error(f"Falha ao instalar pacote {package_name}: {result['stderr']}")
            return False

    def remove_package(self, package_name):
        """Remove um pacote do sistema remoto."""
        self.logger.info(f"Removendo pacote {package_name} em {self.ssh.host}")
        command = f"apt-get remove -y {package_name}"
        result = self.ssh.execute(command, sudo=True)
        
        if result and result['status'] == 0:
            self.logger.info(f"Pacote {package_name} removido com sucesso.")
            return True
        else:
            self.logger.error(f"Falha ao remover pacote {package_name}: {result['stderr']}")
            return False
