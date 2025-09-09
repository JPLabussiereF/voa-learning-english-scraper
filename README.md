# 🌟 VOA Learning English Daily Scraper

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Automation](https://img.shields.io/badge/Automation-Daily-orange.svg)](https://github.com/yourusername/voa-learning-english-scraper)

Aplicação Python que automatiza a coleta diária de notícias do **VOA Learning English** e envia por email para prática de inglês. Perfeito para quem quer manter uma rotina consistente de estudos!

## ✨ Funcionalidades

- 🎯 **Scraping Inteligente**: Coleta automaticamente notícias aleatórias do VOA Learning English
- 📧 **Email Responsivo**: Envia emails HTML formatados com design profissional
- ⏰ **Agendamento Automático**: Execução diária programada (padrão: 4:30 AM)
- 🔒 **Configuração Segura**: Credenciais protegidas via arquivo `.env`
- 🌍 **Fuso Horário**: Suporte a diferentes fusos (padrão: América/São Paulo)
- 📱 **Multi-provedor**: Suporte Gmail, Outlook, Yahoo e outros

## 🚀 Instalação Rápida

### 1. Clone o repositório
```bash
git clone https://github.com/yourusername/voa-learning-english-scraper.git
cd voa-learning-english-scraper
```

### 2. Instale as dependências
```bash
pip install -r requirements.txt
```

### 3. Configure suas credenciais
```bash
# Copie o arquivo de exemplo
cp .env.example .env

# Edite com suas informações
nano .env  # ou seu editor preferido
```

### 4. Execute
```bash
python voa_scraper.py
```

## ⚙️ Configuração do Gmail

Para usar Gmail, você precisa de uma **Senha de App**:

1. Acesse [Conta Google](https://myaccount.google.com/)
2. **Segurança** → **Verificação em duas etapas** (deve estar ativa)
3. **Senhas de app** → **Selecionar app** → **Outro**
4. Digite "VOA Scraper" → **Gerar**
5. Use a senha de 16 caracteres no arquivo `.env`

## 📝 Arquivo .env

```bash
# Configurações do Servidor SMTP
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Email que enviará as mensagens
SENDER_EMAIL=seu_email@gmail.com

# Senha de app do Gmail (16 caracteres)
SENDER_PASSWORD=sua_senha_de_app_aqui

# Email que receberá as notícias
RECIPIENT_EMAIL=destinatario@gmail.com

# Configurações opcionais
TIMEZONE=America/Sao_Paulo
SCHEDULE_TIME=04:30
```

## 🧪 Testando a Aplicação

Para fazer um teste imediato, descomente a linha no código:

```python
# scraper.daily_news_task()  # ← remova o #
```

Ou execute o arquivo `teste.py` que já tem o teste habilitado.

## 📧 Outros Provedores de Email

### Outlook/Hotmail
```bash
SMTP_SERVER=smtp-mail.outlook.com
SMTP_PORT=587
```

### Yahoo
```bash
SMTP_SERVER=smtp.mail.yahoo.com
SMTP_PORT=587
```

## 📂 Estrutura do Projeto

```
voa-learning-english-scraper/
├── voa_scraper.py      # Código principal
├── teste.py           # Versão de teste
├── requirements.txt   # Dependências Python
├── .env.example      # Modelo de configuração
├── .env             # Suas configurações (criar)
├── .gitignore       # Arquivos ignorados
└── README.md        # Este arquivo
```

## 🛠️ Como Funciona

1. **Coleta**: Acessa o VOA Learning English e seleciona uma notícia aleatória
2. **Processamento**: Extrai título, conteúdo e URL da notícia
3. **Email**: Envia email HTML formatado com a notícia e dicas de estudo
4. **Agendamento**: Repete automaticamente no horário configurado

## 🎯 Dicas de Uso

- **Estude Consistentemente**: Configure para um horário fixo diário
- **Pratique Ativamente**: Use as dicas incluídas no email
- **Mantenha Rodando**: Execute em um servidor para funcionamento 24/7
- **Personalize**: Ajuste horário e fuso conforme sua rotina

## 🔒 Segurança

- ⚠️ **NUNCA** commite o arquivo `.env` para repositórios públicos
- 🔐 Use sempre senhas de app, nunca sua senha principal
- 📁 O `.gitignore` já protege arquivos sensíveis

## 🐛 Solução de Problemas

### Erro de autenticação Gmail
- ✅ Verificação em 2 etapas deve estar ativa
- 🔑 Use senha de app, não senha normal
- 📧 Confirme se o email está correto

### Programa não executa no horário
- 🔄 Mantenha o programa rodando continuamente
- 🌍 Verifique o fuso horário configurado
- ⏰ Teste com `teste.py` primeiro

### Erro ao encontrar notícias
- 🌐 VOA pode ter mudado a estrutura do site
- 🧪 Execute um teste manual primeiro
- 📡 Verifique sua conexão com internet

## 🚀 Próximos Passos

Após configurar com sucesso:

- **Deploy**: Configure em um VPS para execução 24/7
- **Serviço**: Transforme em serviço do sistema (systemd)
- **Expansão**: Adicione outras fontes de notícias
- **Personalização**: Customize templates de email

## 📦 Dependências

- `requests` - Requisições HTTP
- `beautifulsoup4` - Parsing HTML
- `schedule` - Agendamento de tarefas
- `pytz` - Manipulação de fusos horários
- `python-dotenv` - Carregamento de variáveis de ambiente

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abrir um Pull Request

## 💬 Suporte

Se encontrar problemas:

1. Verifique a seção [Solução de Problemas](#-solução-de-problemas)
2. Abra uma [Issue](https://github.com/JPLabussiereF/voa-learning-english-scraper/issues)
3. Inclua logs de erro e configurações (sem dados sensíveis)

---

**Desenvolvido com ❤️ para estudantes de inglês!**

*Mantenha sua prática diária de inglês automatizada e consistente* 🎓✨