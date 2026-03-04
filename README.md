# 🛒 Lista de Compras — Flask + SQLite

App web leve para gerenciar lista de mercado. Roda em qualquer hardware Debian/Linux.

## Requisitos

- Python 3.8+
- pip

## Instalação

```bash
# 1. Instale o Flask
pip install -r requirements.txt

# 2. Inicie o servidor
python app.py
```

Acesse via navegador em: `http://<IP-DO-SERVIDOR>:5000`

## Rodar como serviço (opcional, para iniciar junto com o sistema)

Crie o arquivo `/etc/systemd/system/lista-compras.service`:

```ini
[Unit]
Description=Lista de Compras Flask App
After=network.target

[Service]
User=<seu-usuario>
WorkingDirectory=/caminho/para/lista-compras
ExecStart=/usr/bin/python3 app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Depois ative:

```bash
sudo systemctl daemon-reload
sudo systemctl enable lista-compras
sudo systemctl start lista-compras
```

## Dados

O banco `lista.db` é criado automaticamente na primeira execução.
Não apague esse arquivo — ele contém todos os seus dados.
