import paramiko
import logging

class SSHClient:
    """Gerencia conexões SSH e execução de comandos remotos."""
    def __init__(self, host, user, password=None, key_path=None):
        self.host = host
        self.user = user
        self.password = password
        self.key_path = key_path
        self.client = None
        self.logger = logging.getLogger("InfraAutomation.SSH")

    def connect(self):
        """Estabelece a conexão SSH."""
        try:
            self.client = paramiko.SSHClient()
            self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            
            if self.key_path:
                self.client.connect(self.host, username=self.user, key_filename=self.key_path)
            else:
                self.client.connect(self.host, username=self.user, password=self.password)
            
            self.logger.info(f"Conectado com sucesso a {self.host}")
            return True
        except Exception as e:
            self.logger.error(f"Falha ao conectar a {self.host}: {str(e)}")
            return False

    def execute(self, command, sudo=False):
        """Executa um comando remotamente."""
        if not self.client:
            self.logger.error("Cliente SSH não conectado.")
            return None

        if sudo:
            command = f"sudo -S {command}"

        self.logger.debug(f"Executando comando em {self.host}: {command}")
        
        try:
            stdin, stdout, stderr = self.client.exec_command(command)
            
            if sudo and self.password:
                stdin.write(self.password + '\n')
                stdin.flush()

            exit_status = stdout.channel.recv_exit_status()
            output = stdout.read().decode().strip()
            error = stderr.read().decode().strip()

            return {
                'status': exit_status,
                'stdout': output,
                'stderr': error
            }
        except Exception as e:
            self.logger.error(f"Erro ao executar comando: {str(e)}")
            return None

    def close(self):
        """Fecha a conexão SSH."""
        if self.client:
            self.client.close()
            self.logger.info(f"Conexão com {self.host} fechada.")
