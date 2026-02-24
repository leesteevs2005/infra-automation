import logging

class UserManager:
    """Gerencia a criação e remoção de usuários no Linux."""
    def __init__(self, ssh_client):
        self.ssh = ssh_client
        self.logger = logging.getLogger("InfraAutomation.User")

    def create_user(self, username, password=None, groups=None):
        """Cria um novo usuário no sistema remoto."""
        self.logger.info(f"Criando usuário {username} em {self.ssh.host}")
        
        # Comando básico de criação
        command = f"useradd -m {username}"
        
        if groups:
            command += f" -G {','.join(groups)}"
        
        result = self.ssh.execute(command, sudo=True)
        
        if result and result['status'] == 0:
            self.logger.info(f"Usuário {username} criado com sucesso.")
            
            if password:
                # Define a senha se fornecida
                pass_cmd = f"echo '{username}:{password}' | chpasswd"
                self.ssh.execute(pass_cmd, sudo=True)
            return True
        else:
            self.logger.error(f"Falha ao criar usuário {username}: {result['stderr']}")
            return False

    def delete_user(self, username):
        """Remove um usuário do sistema remoto."""
        self.logger.info(f"Removendo usuário {username} em {self.ssh.host}")
        command = f"userdel -r {username}"
        result = self.ssh.execute(command, sudo=True)
        
        if result and result['status'] == 0:
            self.logger.info(f"Usuário {username} removido com sucesso.")
            return True
        else:
            self.logger.error(f"Falha ao remover usuário {username}: {result['stderr']}")
            return False
