import yaml
import os
import sys
from .logger import setup_logger
from .ssh_client import SSHClient
from .user_manager import UserManager
from .package_manager import PackageManager
from .service_manager import ServiceManager

def load_config(config_path):
    """Carrega as configurações do arquivo YAML."""
    if not os.path.exists(config_path):
        print(f"Erro: Arquivo de configuração não encontrado em {config_path}")
        sys.exit(1)
    
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def run_automation(config):
    """Executa as tarefas de automação em todos os servidores configurados."""
    logger = setup_logger()
    logger.info("--- Iniciando Ciclo de Automação de Infraestrutura ---")

    for server in config['servers']:
        host = server['host']
        user = server['user']
        password = server.get('password')
        key_path = server.get('key_path')

        ssh = SSHClient(host, user, password, key_path)
        
        if not ssh.connect():
            logger.error(f"Falha ao conectar ao servidor {host}. Pulando...")
            continue

        try:
            # 1. Gerenciamento de Usuários
            user_mgr = UserManager(ssh)
            for user_task in config['tasks'].get('users', []):
                user_mgr.create_user(
                    user_task['username'], 
                    user_task.get('password'), 
                    user_task.get('groups')
                )

            # 2. Gerenciamento de Pacotes
            pkg_mgr = PackageManager(ssh)
            for package in config['tasks'].get('packages', []):
                pkg_mgr.install_package(package)

            # 3. Gerenciamento de Serviços
            svc_mgr = ServiceManager(ssh)
            for svc_task in config['tasks'].get('services', []):
                svc_mgr.manage_service(svc_task['name'], svc_task['action'])
                if svc_task.get('enable'):
                    svc_mgr.manage_service(svc_task['name'], 'enable')

            logger.info(f"Automação concluída com sucesso para o servidor {host}")

        except Exception as e:
            logger.error(f"Erro durante a automação no servidor {host}: {str(e)}")
        
        finally:
            ssh.close()

    logger.info("--- Ciclo de Automação Finalizado ---")

def main():
    """Ponto de entrada principal do script."""
    config_path = os.path.join(os.path.dirname(__file__), '../config/inventory.yaml')
    config = load_config(config_path)
    run_automation(config)

if __name__ == "__main__":
    main()
