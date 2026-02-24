# Automação de Infraestrutura com Python

Este projeto demonstra uma solução robusta e modular para a automação de tarefas comuns de gerenciamento de infraestrutura em servidores Linux, utilizando Python e conexão SSH remota. O objetivo é simplificar e padronizar operações como criação de usuários, instalação de pacotes e gerenciamento de serviços, reduzindo a intervenção manual e aumentando a eficiência operacional.

## 🎯 Objetivo do Projeto

O principal objetivo é fornecer uma ferramenta flexível e extensível para administradores de sistemas e equipes DevOps automatizarem tarefas repetitivas em múltiplos servidores Linux. Através de um arquivo de configuração centralizado, é possível definir o estado desejado da infraestrutura e aplicar essas configurações de forma consistente e auditável.

## 🛠️ Tecnologias Utilizadas

| Categoria         | Tecnologia       | Descrição                                                                                             |
| :---------------- | :--------------- | :---------------------------------------------------------------------------------------------------- |
| **Linguagem**     | Python 3.x       | Linguagem principal para o desenvolvimento da lógica de automação.                                    |
| **Conexão Remota**| Paramiko         | Biblioteca Python para implementação do protocolo SSHv2, permitindo conexão segura e execução de comandos remotos. |
| **Configuração**  | YAML             | Formato de serialização de dados para definir o inventário de servidores e as tarefas a serem executadas. |
| **Logging**       | `logging` (Python)| Módulo padrão para registro detalhado de eventos, facilitando o monitoramento e a depuração das operações. |
| **Gerenciamento de Usuários** | Comandos `useradd`, `chpasswd`, `userdel` | Utilizados para criar, definir senhas e remover usuários no sistema Linux remoto. |
| **Gerenciamento de Pacotes** | `apt-get` (Debian/Ubuntu) | Ferramenta de linha de comando para instalação e remoção de pacotes em sistemas baseados em Debian. |
| **Gerenciamento de Serviços** | `systemctl` (systemd) | Utilizado para controlar o estado de serviços (iniciar, parar, reiniciar, habilitar, desabilitar) em sistemas Linux modernos. |

## 📁 Estrutura do Projeto

```text
infra_automation/
├── src/                    # Código fonte da aplicação
│   ├── __init__.py         # Inicialização do pacote Python
│   ├── main.py             # Script principal de execução da automação
│   ├── ssh_client.py       # Módulo para gerenciamento de conexão SSH
│   ├── user_manager.py     # Módulo para gerenciamento de usuários Linux
│   ├── package_manager.py  # Módulo para gerenciamento de pacotes Linux
│   ├── service_manager.py  # Módulo para gerenciamento de serviços Linux
│   └── logger.py           # Módulo para configuração e uso de logs
├── config/                 # Arquivos de configuração
│   └── inventory.yaml      # Exemplo de arquivo de inventário e tarefas
├── logs/                   # Diretório para arquivos de log
├── requirements.txt        # Dependências do projeto Python
└── README.md               # Este arquivo de documentação
```

## 🚀 Como Instalar

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/seu-usuario/infra_automation.git
    cd infra_automation
    ```
    *(Nota: Substitua `https://github.com/seu-usuario/infra_automation.git` pelo caminho real do seu repositório, se aplicável.)*

2.  **Crie e ative um ambiente virtual (recomendado):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

## ⚙️ Como Configurar

O projeto utiliza o arquivo `config/inventory.yaml` para definir os servidores alvo e as tarefas a serem executadas. Edite este arquivo conforme suas necessidades:

```yaml
# Exemplo de config/inventory.yaml
servers:
  - host: "seu_servidor_1_ip_ou_hostname"
    user: "seu_usuario_ssh"
    password: "sua_senha_ssh" # Use apenas se não usar chave SSH
    # key_path: "/caminho/para/sua/chave_privada.pem" # Caminho para a chave SSH privada
  - host: "seu_servidor_2_ip_ou_hostname"
    user: "outro_usuario"
    key_path: "/caminho/para/outra_chave.pem"

tasks:
  users:
    - username: "devops_admin"
      password: "SenhaSegura123!"
      groups: ["sudo", "docker"]
    - username: "app_user"
      password: "AppPass@2024"

  packages:
    - "nginx"
    - "git"
    - "htop"

  services:
    - name: "nginx"
      action: "start" # Ações: start, stop, restart, enable, disable
      enable: true    # Habilita o serviço para iniciar no boot
    - name: "apache2"
      action: "stop"
```

**Observações de Segurança:**
*   É altamente recomendado usar **chaves SSH** (`key_path`) em vez de senhas (`password`) para maior segurança. Se usar chave, certifique-se de que ela não tenha passphrase ou que o Paramiko possa acessá-la.
*   O usuário SSH configurado (`user`) deve ter permissões `sudo` nos servidores remotos para executar as tarefas de gerenciamento.

## 🏃 Exemplo de Execução Real

Após configurar o `inventory.yaml` e instalar as dependências, você pode executar o script principal:

```bash
# Certifique-se de que o ambiente virtual está ativado
source venv/bin/activate

# Execute o script de automação
python3 src/main.py
```

O script se conectará a cada servidor listado no `inventory.yaml` e executará as tarefas definidas (criação de usuários, instalação de pacotes, gerenciamento de serviços). Todos os eventos serão registrados no console e no arquivo de log `logs/automation.log`.

### Exemplo de Saída (console e log):

```
2024-02-24 10:00:00,123 - InfraAutomation - INFO - --- Iniciando Ciclo de Automação de Infraestrutura ---
2024-02-24 10:00:00,456 - InfraAutomation.SSH - INFO - Conectado com sucesso a seu_servidor_1_ip_ou_hostname
2024-02-24 10:00:00,789 - InfraAutomation.User - INFO - Criando usuário devops_admin em seu_servidor_1_ip_ou_hostname
2024-02-24 10:00:01,234 - InfraAutomation.User - INFO - Usuário devops_admin criado com sucesso.
2024-02-24 10:00:01,567 - InfraAutomation.Package - INFO - Instalando pacote nginx em seu_servidor_1_ip_ou_hostname
2024-02-24 10:00:05,890 - InfraAutomation.Package - INFO - Pacote nginx instalado com sucesso.
2024-02-24 10:00:06,123 - InfraAutomation.Service - INFO - Executando ação start no serviço nginx em seu_servidor_1_ip_ou_hostname
2024-02-24 10:00:06,567 - InfraAutomation.Service - INFO - Ação start no serviço nginx concluída com sucesso.
2024-02-24 10:00:06,890 - InfraAutomation - INFO - Automação concluída com sucesso para o servidor seu_servidor_1_ip_ou_hostname
2024-02-24 10:00:07,123 - InfraAutomation.SSH - INFO - Conexão com seu_servidor_1_ip_ou_hostname fechada.
2024-02-24 10:00:07,456 - InfraAutomation - INFO - --- Ciclo de Automação Finalizado ---
```

## 🤝 Contribuição

Sinta-se à vontade para contribuir com melhorias, como suporte a outros gerenciadores de pacotes (yum, dnf), módulos adicionais de automação (configuração de firewall, deploy de arquivos) ou integração com ferramentas de orquestração maiores.

## 📄 Licença

Este projeto está licenciado sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes. (O arquivo LICENSE não foi criado neste exemplo, mas é uma boa prática incluí-lo em projetos reais).
