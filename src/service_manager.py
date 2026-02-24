import logging

class ServiceManager:
    """Gerencia serviços no Linux usando systemd."""
    def __init__(self, ssh_client):
        self.ssh = ssh_client
        self.logger = logging.getLogger("InfraAutomation.Service")

    def manage_service(self, service_name, action):
        """Gerencia um serviço (start, stop, restart, enable, disable)."""
        self.logger.info(f"Executando ação {action} no serviço {service_name} em {self.ssh.host}")
        
        command = f"systemctl {action} {service_name}"
        result = self.ssh.execute(command, sudo=True)
        
        if result and result['status'] == 0:
            self.logger.info(f"Ação {action} no serviço {service_name} concluída com sucesso.")
            return True
        else:
            self.logger.error(f"Falha ao executar ação {action} no serviço {service_name}: {result['stderr']}")
            return False

    def is_service_running(self, service_name):
        """Verifica se um serviço está em execução."""
        self.logger.info(f"Verificando status do serviço {service_name} em {self.ssh.host}")
        
        command = f"systemctl is-active {service_name}"
        result = self.ssh.execute(command, sudo=True)
        
        if result and result['stdout'] == 'active':
            self.logger.info(f"Serviço {service_name} está ativo.")
            return True
        else:
            self.logger.info(f"Serviço {service_name} não está ativo.")
            return False
