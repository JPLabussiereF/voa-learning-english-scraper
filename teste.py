import requests
from bs4 import BeautifulSoup
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import schedule
import time
from datetime import datetime
import random
import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import pytz
from dotenv import load_dotenv  

load_dotenv()  


class VOANewsScraper:
    def __init__(self, email_config):
        """
        Inicializa o scraper com configurações de email
        
        Args:
            email_config (dict): Dicionário com configurações de email
                - smtp_server: servidor SMTP (ex: 'smtp.gmail.com')
                - smtp_port: porta SMTP (ex: 587)
                - sender_email: email do remetente
                - sender_password: senha ou app password
                - recipient_email: email do destinatário
        """
        self.email_config = email_config
        self.base_url = "https://learningenglish.voanews.com"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def get_random_news(self):
        """
        Coleta uma notícia aleatória do VOA Learning English
        
        Returns:
            dict: Dicionário com título, conteúdo, URL e data da notícia
        """
        try:
            # Primeira página para pegar links das notícias
            response = requests.get(self.base_url, headers=self.headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Busca por links de notícias
            news_links = []
            
            # Procura por diferentes padrões de links de notícias
            for link in soup.find_all('a', href=True):
                href = link['href']
                if '/a/' in href and 'learningenglish.voanews.com' in href:
                    news_links.append(href)
                elif href.startswith('/a/'):
                    news_links.append(self.base_url + href)
            
            # Remove duplicatas
            news_links = list(set(news_links))
            
            if not news_links:
                raise Exception("Nenhuma notícia encontrada")
            
            # Seleciona uma notícia aleatória
            selected_url = random.choice(news_links)
            
            # Faz scraping da notícia selecionada
            news_response = requests.get(selected_url, headers=self.headers)
            news_response.raise_for_status()
            
            news_soup = BeautifulSoup(news_response.content, 'html.parser')
            
            # Extrai título
            title = None
            title_selectors = ['h1', '.title', '.headline', 'title']
            for selector in title_selectors:
                title_element = news_soup.find(selector)
                if title_element:
                    title = title_element.get_text().strip()
                    break
            
            # Extrai conteúdo
            content = []
            content_selectors = ['.content', '.article-content', '.story-content', 'article p', '.wsw p']
            
            for selector in content_selectors:
                paragraphs = news_soup.select(selector)
                if paragraphs:
                    for p in paragraphs:
                        text = p.get_text().strip()
                        if text and len(text) > 50:  # Filtra parágrafos muito curtos
                            content.append(text)
                    if content:
                        break
            
            # Se não encontrou conteúdo específico, pega todos os parágrafos
            if not content:
                all_paragraphs = news_soup.find_all('p')
                for p in all_paragraphs:
                    text = p.get_text().strip()
                    if text and len(text) > 50:
                        content.append(text)
            
            # Data atual
            current_date = datetime.now(pytz.timezone('America/Sao_Paulo')).strftime('%d/%m/%Y')
            
            return {
                'title': title or "VOA Learning English - Notícia do Dia",
                'content': content,
                'url': selected_url,
                'date': current_date
            }
            
        except Exception as e:
            print(f"Erro ao coletar notícia: {e}")
            return None
    
    def create_pdf(self, news_data, filename="voa_news.pdf"):
        """
        Cria um PDF com o conteúdo da notícia
        
        Args:
            news_data (dict): Dados da notícia
            filename (str): Nome do arquivo PDF
            
        Returns:
            str: Caminho do arquivo PDF criado
        """
        try:
            doc = SimpleDocTemplate(filename, pagesize=letter)
            styles = getSampleStyleSheet()
            
            # Estilo personalizado para título
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=16,
                spaceAfter=30,
                textColor='darkblue'
            )
            
            # Estilo para corpo do texto
            body_style = ParagraphStyle(
                'CustomBody',
                parent=styles['Normal'],
                fontSize=11,
                spaceAfter=12,
                leftIndent=0,
                rightIndent=0
            )
            
            story = []
            
            # Título
            story.append(Paragraph(news_data['title'], title_style))
            story.append(Spacer(1, 20))
            
            # Informações da fonte
            info_text = f"<b>Fonte:</b> VOA Learning English<br/><b>Data:</b> {news_data['date']}<br/><b>URL:</b> {news_data['url']}"
            story.append(Paragraph(info_text, styles['Normal']))
            story.append(Spacer(1, 20))
            
            # Conteúdo
            if news_data['content']:
                for paragraph in news_data['content']:
                    story.append(Paragraph(paragraph, body_style))
                    story.append(Spacer(1, 10))
            else:
                story.append(Paragraph("Conteúdo não disponível. Visite o link acima para ler a notícia completa.", body_style))
            
            doc.build(story)
            return filename
            
        except Exception as e:
            print(f"Erro ao criar PDF: {e}")
            return None
    
    def send_email(self, news_data, pdf_path):
        """
        Envia email com a notícia e PDF anexado
        
        Args:
            news_data (dict): Dados da notícia
            pdf_path (str): Caminho do arquivo PDF
        """
        try:
            # Data para o assunto
            brazil_tz = pytz.timezone('America/Sao_Paulo')
            current_date = datetime.now(brazil_tz)
            formatted_date = current_date.strftime('%d/%m/%Y')
            
            # Configuração do email
            msg = MIMEMultipart()
            msg['From'] = self.email_config['sender_email']
            msg['To'] = self.email_config['recipient_email']
            msg['Subject'] = f"Prática Diária de Inglês - {formatted_date}"
            
            # Corpo do email
            email_body = f"""
            <html>
                <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                    <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                        <h2 style="color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px;">
                            🌟 Sua Prática Diária de Inglês chegou!
                        </h2>
                        
                        <p style="font-size: 16px;">Olá! 👋</p>
                        
                        <p>Aqui está sua notícia do dia do <strong>VOA Learning English</strong> para praticar seu inglês:</p>
                        
                        <div style="background-color: #f8f9fa; padding: 15px; border-left: 4px solid #3498db; margin: 20px 0;">
                            <h3 style="color: #2c3e50; margin-top: 0;">{news_data['title']}</h3>
                            <p style="color: #7f8c8d; margin-bottom: 0;">
                                <strong>Data:</strong> {news_data['date']}<br>
                                <strong>Fonte:</strong> VOA Learning English
                            </p>
                        </div>
                        
                        <p>📎 <strong>PDF em anexo</strong> - A notícia completa está no arquivo PDF anexo para você ler com calma!</p>
                        
                        <div style="background-color: #e8f5e8; padding: 15px; border-radius: 5px; margin: 20px 0;">
                            <h4 style="color: #27ae60; margin-top: 0;">💡 Dicas para aproveitar melhor:</h4>
                            <ul>
                                <li>Leia primeiro sem traduzir - tente entender pelo contexto</li>
                                <li>Anote palavras novas que encontrar</li>
                                <li>Leia em voz alta para praticar a pronúncia</li>
                                <li>Resuma o que leu em suas próprias palavras</li>
                            </ul>
                        </div>
                        
                        <p>🔗 <strong>Link original:</strong> <a href="{news_data['url']}" style="color: #3498db;">{news_data['url']}</a></p>
                        
                        <hr style="margin: 30px 0; border: none; border-top: 1px solid #bdc3c7;">
                        
                        <p style="font-size: 14px; color: #7f8c8d; text-align: center;">
                            <em>Continue praticando todos os dias! 📚✨</em><br>
                            Este email foi enviado automaticamente às 4:30 AM (horário de Brasília)
                        </p>
                    </div>
                </body>
            </html>
            """
            
            msg.attach(MIMEText(email_body, 'html', 'utf-8'))
            
            # Anexa o PDF
            if pdf_path and os.path.exists(pdf_path):
                with open(pdf_path, "rb") as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())
                
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename= voa_news_{formatted_date.replace("/", "_")}.pdf'
                )
                msg.attach(part)
            
            # Envia o email
            server = smtplib.SMTP(self.email_config['smtp_server'], self.email_config['smtp_port'])
            server.starttls()
            server.login(self.email_config['sender_email'], self.email_config['sender_password'])
            text = msg.as_string()
            server.sendmail(self.email_config['sender_email'], self.email_config['recipient_email'], text)
            server.quit()
            
            print(f"Email enviado com sucesso para {self.email_config['recipient_email']}")
            
        except Exception as e:
            print(f"Erro ao enviar email: {e}")
    
    def daily_news_task(self):
        """
        Tarefa principal que coleta notícia, cria PDF e envia email
        """
        print(f"Executando tarefa diária às {datetime.now(pytz.timezone('America/Sao_Paulo'))}")
        
        # Coleta notícia
        news_data = self.get_random_news()
        if not news_data:
            print("Falha ao coletar notícia")
            return
        
        print(f"Notícia coletada: {news_data['title']}")
        
        # Cria PDF
        pdf_filename = f"voa_news_{datetime.now().strftime('%Y_%m_%d')}.pdf"
        pdf_path = self.create_pdf(news_data, pdf_filename)
        
        if not pdf_path:
            print("Falha ao criar PDF")
            return
        
        print(f"PDF criado: {pdf_path}")
        
        # Envia email
        self.send_email(news_data, pdf_path)
        
        # Remove o PDF após enviar
        try:
            if os.path.exists(pdf_path):
                os.remove(pdf_path)
                print(f"PDF {pdf_path} removido")
        except Exception as e:
            print(f"Erro ao remover PDF: {e}")

def load_email_config():
    """
    Carrega configurações de email do arquivo .env
    
    Returns:
        dict: Configurações de email ou None se houver erro
    """
    try:
        config = {
            'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
            'smtp_port': int(os.getenv('SMTP_PORT', '587')),
            'sender_email': os.getenv('SENDER_EMAIL'),
            'sender_password': os.getenv('SENDER_PASSWORD'),
            'recipient_email': os.getenv('RECIPIENT_EMAIL'),
            'timezone': os.getenv('TIMEZONE', 'America/Sao_Paulo'),
            'schedule_time': os.getenv('SCHEDULE_TIME', '04:30')
        }
        
        # Verifica se os campos obrigatórios estão preenchidos
        required_fields = ['sender_email', 'sender_password', 'recipient_email']
        missing_fields = [field for field in required_fields if not config[field]]
        
        if missing_fields:
            print(f"❌ Erro: Campos obrigatórios não encontrados no .env: {', '.join(missing_fields)}")
            print("📝 Verifique se o arquivo .env existe e contém todas as configurações necessárias.")
            return None
            
        return config
        
    except Exception as e:
        print(f"❌ Erro ao carregar configurações do .env: {e}")
        return None

def main():
    """
    Função principal - Carrega configurações do .env
    """
    
    # Carrega configurações do arquivo .env
    email_config = load_email_config()
    if not email_config:
        print("\n🔧 Como resolver:")
        print("1. Copie o arquivo '.env.example' para '.env'")
        print("2. Edite o arquivo '.env' com suas credenciais reais")
        print("3. Execute o programa novamente")
        return
    
    print("✅ Configurações carregadas com sucesso do arquivo .env")
    print(f"📧 Email remetente: {email_config['sender_email']}")
    print(f"📥 Email destinatário: {email_config['recipient_email']}")
    print(f"⏰ Horário programado: {email_config['schedule_time']} ({email_config['timezone']})")
    
    # Inicializa o scraper
    scraper = VOANewsScraper(email_config)
    
    # Agenda a tarefa para o horário configurado
    schedule.every().day.at(email_config['schedule_time']).do(scraper.daily_news_task)
    
    print("\n🚀 Scraper VOA Learning English iniciado!")
    print(f"📅 Programado para executar diariamente às {email_config['schedule_time']} ({email_config['timezone']})")
    print("⏰ Aguardando próxima execução...")
    print("\nPressione Ctrl+C para parar o programa\n")
    
    # Para testar imediatamente, descomente a linha abaixo:
    scraper.daily_news_task()
    
    # Loop principal
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Verifica a cada minuto
    except KeyboardInterrupt:
        print("\n👋 Programa interrompido pelo usuário")

if __name__ == "__main__":
    main()