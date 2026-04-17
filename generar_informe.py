from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image,
                                 Table, TableStyle, HRFlowable, PageBreak)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image as PILImage
import os

BASE = 'C:/Users/jeffe/Documents/PAO7/Eva_s/PracticaInstalacion'
IMGS = BASE + '/capturas_imgs2'
OUT  = BASE + '/Informe_Practica_JeffersonJordan.pdf'

W, H = A4
MARGIN = 2*cm

# ── Styles ────────────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()

def s(name, parent='Normal', **kw):
    return ParagraphStyle(name, parent=styles[parent], **kw)

title_style    = s('TitleMain', fontSize=13, fontName='Helvetica-Bold', alignment=TA_CENTER, spaceAfter=4)
subtitle_style = s('Subtitle',  fontSize=11, fontName='Helvetica-Bold', alignment=TA_CENTER, spaceAfter=4)
heading_style  = s('Heading',   fontSize=11, fontName='Helvetica-Bold', spaceBefore=12, spaceAfter=6)
body_style     = s('Body',      fontSize=10, leading=14, alignment=TA_JUSTIFY, spaceAfter=6)
caption_style  = s('Caption',   fontSize=9,  fontName='Helvetica-Oblique', alignment=TA_CENTER, spaceAfter=8)
code_style     = s('Code',      fontSize=9,  fontName='Courier', backColor=colors.HexColor('#F4F4F4'),
                   leftIndent=12, spaceAfter=6, leading=13)
bold_body      = s('BoldBody',  fontSize=10, fontName='Helvetica-Bold', spaceAfter=4)

def img_fit(path, max_w=14*cm, max_h=9*cm):
    """Return an Image flowable scaled to fit within max dimensions."""
    try:
        with PILImage.open(path) as im:
            pw, ph = im.size
        ratio = min(max_w/pw, max_h/ph)
        return Image(path, width=pw*ratio, height=ph*ratio)
    except Exception as e:
        return Paragraph(f'[Imagen no disponible: {e}]', caption_style)

def section(story, num, title):
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(f'{num}.&nbsp;&nbsp;{title}', heading_style))
    story.append(HRFlowable(width='100%', thickness=0.5, color=colors.black, spaceAfter=6))

def img_block(story, rel_id, caption):
    path = f'{IMGS}/{rel_id}.png'
    if os.path.exists(path):
        story.append(Spacer(1, 0.2*cm))
        im = img_fit(path)
        story.append(Table([[im]], colWidths=[14*cm],
                           style=[('ALIGN',(0,0),(-1,-1),'CENTER')]))
        story.append(Paragraph(f'<i>Figura: {caption}</i>', caption_style))
    else:
        story.append(Paragraph(f'[Imagen faltante: {rel_id}]', caption_style))

# ── Document ──────────────────────────────────────────────────────────────────
doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=MARGIN, rightMargin=MARGIN,
                        topMargin=1.5*cm, bottomMargin=2*cm)
story = []

# ── HEADER ────────────────────────────────────────────────────────────────────
espoch_logo = BASE + '/capturas_imgs2/rId6.png'  # fallback if no espoch logo
facultad_logo = BASE + '/logo_facultad_Fie.jpg'

logo_espoch_path = 'C:/Users/jeffe/Documents/PAO7/Eva_s/PracticaInstalacion/capturas_imgs2/rId6.png'

header_data = [
    [
        Image(facultad_logo, width=2.8*cm, height=2.8*cm) if os.path.exists(facultad_logo) else '',
        Table([
            [Paragraph('ESCUELA SUPERIOR POLITÉCNICA DE CHIMBORAZO', title_style)],
            [Paragraph('FACULTAD DE INFORMÁTICA Y ELECTRÓNICA', subtitle_style)],
            [Paragraph('CARRERA DE INGENIERÍA EN SISTEMAS', subtitle_style)],
        ], colWidths=[11*cm]),
        Image(facultad_logo, width=2.8*cm, height=2.8*cm) if os.path.exists(facultad_logo) else '',
    ]
]
header_table = Table(header_data, colWidths=[3*cm, 11*cm, 3*cm])
header_table.setStyle(TableStyle([
    ('ALIGN',    (0,0), (-1,-1), 'CENTER'),
    ('VALIGN',   (0,0), (-1,-1), 'MIDDLE'),
    ('LINEBELOW',(0,0), (-1,0),  0.5, colors.black),
]))
story.append(header_table)
story.append(Spacer(1, 0.4*cm))

story.append(Paragraph('GUÍA DE LABORATORIO DE ADMINISTRACIÓN DE INFRAESTRUCTURA TECNOLÓGICA', subtitle_style))
story.append(Paragraph('PARALELO: 1', subtitle_style))
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph('PRÁCTICA No. 3 - INSTALACIÓN DE MOODLE CON DOCKER', subtitle_style))
story.append(Spacer(1, 0.5*cm))

# ── 1. DATOS GENERALES ────────────────────────────────────────────────────────
section(story, 1, 'DATOS GENERALES')

datos_data = [
    [Paragraph('<b>NOMBRE:</b>', body_style), Paragraph('Jefferson Jahyr Jordan Cabrera', body_style),
     Paragraph('<b>CÓDIGO:</b>', body_style), Paragraph('7343', body_style)],
    ['', '', '', ''],
    [Paragraph('<b>GRUPO No.:</b>', body_style), Paragraph('No aplica', body_style), '', ''],
    ['', '', '', ''],
    [Paragraph('<b>FECHA DE REALIZACIÓN:</b>', body_style), Paragraph('16/04/2026', body_style),
     Paragraph('<b>FECHA DE ENTREGA:</b>', body_style), Paragraph('16/04/2026', body_style)],
]
datos_table = Table(datos_data, colWidths=[4.5*cm, 5.5*cm, 4.5*cm, 3.5*cm])
datos_table.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
story.append(datos_table)

# ── 2. OBJETIVO ───────────────────────────────────────────────────────────────
section(story, 2, 'OBJETIVO')
story.append(Paragraph(
    'Implementar Moodle 5.3dev en un entorno local mediante Docker Desktop con WSL2, '
    'construyendo una imagen personalizada de PHP 8.3-Apache, integrando MariaDB 10.11 '
    'como motor de base de datos y PHPMyAdmin como herramienta de administración, '
    'con el fin de disponer de una plataforma LMS funcional lista para configuración '
    'académica, garantizando la correcta instalación de los 490 plugins del núcleo de Moodle.',
    body_style))

# ── 3. INSTRUCCIONES ──────────────────────────────────────────────────────────
section(story, 3, 'INSTRUCCIONES')
instrucciones = [
    '1. Instalar Docker Desktop con soporte WSL2 y Git para Windows.',
    '2. Crear la estructura de carpetas del proyecto en C:\\moodle-docker.',
    '3. Clonar el repositorio oficial de Moodle con git clone.',
    '4. Crear el archivo Dockerfile con PHP 8.3-Apache y todas las extensiones requeridas.',
    '5. Crear el archivo docker-compose.yml con los servicios: db (MariaDB), moodle y phpmyadmin.',
    '6. Definir las variables de entorno en el archivo .env.',
    '7. Construir la imagen con docker compose build --no-cache.',
    '8. Levantar los contenedores con docker compose up -d.',
    '9. Acceder a http://localhost:8080 y completar el instalador web de Moodle.',
    '10. Configurar la base de datos, verificar plugins y completar la instalación.',
    '11. Crear la cuenta de administrador y verificar el funcionamiento del sitio.',
]
for inst in instrucciones:
    story.append(Paragraph(inst, body_style))

# ── 4. MARCO TEÓRICO ──────────────────────────────────────────────────────────
section(story, 4, 'MARCO TEÓRICO')
story.append(Paragraph('<b>Docker y Contenedores</b>', bold_body))
story.append(Paragraph(
    'Docker es una plataforma de virtualización a nivel de sistema operativo que permite '
    'empaquetar aplicaciones y sus dependencias en contenedores ligeros y portables. '
    'Docker Desktop en Windows utiliza WSL2 (Windows Subsystem for Linux 2) como backend, '
    'proporcionando rendimiento nativo de Linux. Docker Compose permite definir y gestionar '
    'aplicaciones multi-contenedor mediante un archivo YAML declarativo.',
    body_style))

story.append(Paragraph('<b>Moodle</b>', bold_body))
story.append(Paragraph(
    'Moodle (Modular Object-Oriented Dynamic Learning Environment) es un sistema de gestión '
    'del aprendizaje (LMS) de código abierto, desarrollado en PHP. La versión 5.x introduce '
    'una estructura de directorio pública (/public) que separa los archivos accesibles por el '
    'servidor web del núcleo de la aplicación. Requiere PHP 8.3+, una base de datos '
    'compatible (MariaDB, MySQL, PostgreSQL) y un servidor web como Apache.',
    body_style))

story.append(Paragraph('<b>MariaDB</b>', bold_body))
story.append(Paragraph(
    'MariaDB es un sistema de gestión de bases de datos relacional derivado de MySQL, '
    'compatible con el estándar SQL y optimizado para alto rendimiento. La versión 10.11 '
    'es una versión LTS (Long Term Support) que ofrece estabilidad para entornos de producción. '
    'Moodle requiere la codificación utf8mb4 con cotejamiento utf8mb4_unicode_ci para soporte '
    'completo de caracteres Unicode.',
    body_style))

story.append(Paragraph('<b>PHPMyAdmin</b>', bold_body))
story.append(Paragraph(
    'PHPMyAdmin es una herramienta web de administración de bases de datos MySQL/MariaDB '
    'que permite gestionar bases de datos, tablas, usuarios y consultas SQL a través de '
    'una interfaz gráfica intuitiva, facilitando la verificación del estado de la instalación.',
    body_style))

# ── 5. ACTIVIDADES ────────────────────────────────────────────────────────────
section(story, 5, 'ACTIVIDADES')

# ── 5.1 Prereqs and structure
story.append(Paragraph('<b>5.1 Requisitos Previos y Estructura del Proyecto</b>', bold_body))
story.append(Paragraph(
    'Se verificó la instalación de Docker Desktop con WSL2 habilitado y Git. '
    'Se creó la estructura de carpetas en C:\\moodle-docker y se descargó el '
    'código fuente de Moodle desde el repositorio oficial:', body_style))
story.append(Paragraph('git clone https://github.com/moodle/moodle.git moodle', code_style))

# Images 0-1: early setup
img_block(story, 'rId6', 'Verificación de Docker Desktop y estructura del proyecto')
img_block(story, 'rId7', 'Clonación del repositorio oficial de Moodle')

# ── 5.2 Dockerfile and docker-compose
story.append(Paragraph('<b>5.2 Configuración del Dockerfile y docker-compose.yml</b>', bold_body))
story.append(Paragraph(
    'Se creó el Dockerfile con imagen base PHP 8.3-Apache, instalando todas las '
    'extensiones requeridas por Moodle 5.x: mysqli, pdo_mysql, intl, zip, gd, soap, '
    'exif, opcache, xsl y sodium. Apache fue configurado para apuntar al directorio '
    '/public propio de Moodle 5.x. El docker-compose.yml define tres servicios: '
    'db (MariaDB 10.11), moodle (imagen personalizada) y phpmyadmin.', body_style))

img_block(story, 'rId8', 'Contenido del Dockerfile personalizado para Moodle 5.x')
img_block(story, 'rId9', 'Archivo docker-compose.yml con los tres servicios definidos')

# ── 5.3 Build and up
story.append(Paragraph('<b>5.3 Construcción y Levantamiento de Contenedores</b>', bold_body))
story.append(Paragraph('Se ejecutaron los siguientes comandos en PowerShell:', body_style))
for cmd in ['cd C:\\moodle-docker', 'docker compose build --no-cache',
            'docker compose up -d', 'docker compose ps']:
    story.append(Paragraph(cmd, code_style))

img_block(story, 'rId10', 'Proceso de construcción de la imagen Docker (docker compose build)')
img_block(story, 'rId11', 'Contenedores levantados - docker compose ps (3 servicios UP)')

# ── 5.4 Web installer
story.append(Paragraph('<b>5.4 Instalación de Moodle vía Navegador Web</b>', bold_body))
story.append(Paragraph(
    'Se accedió a http://localhost:8080. Moodle detectó el archivo config.php '
    'y redirigió al instalador web donde se realizaron las configuraciones necesarias.',
    body_style))

img_block(story, 'rId12', 'Apertura de localhost:8080 - Pantalla inicial del instalador Moodle')
img_block(story, 'rId13', 'Confirmación de rutas del sistema de archivos de Moodle')
img_block(story, 'rId14', 'Primera complicación durante la instalación - error detectado')
img_block(story, 'rId15', 'Selección del driver MariaDB para la conexión a la base de datos')
img_block(story, 'rId16', 'Configuración de la base de datos: host=db, BD=moodle, usuario=moodleuser')
img_block(story, 'rId17', 'Segunda complicación - resolución de credenciales de acceso')
img_block(story, 'rId18', 'Pase exitoso de la verificación de conexión a la base de datos')
img_block(story, 'rId19', 'Comprobaciones del servidor - todos los requisitos OK (PHP 8.3, MariaDB 10.11)')
img_block(story, 'rId20', 'Chequeo de plugins - lista de plugins estándar a instalar (parte 1)')
img_block(story, 'rId21', 'Chequeo de plugins - lista de plugins estándar a instalar (parte 2)')

# ── 5.5 CLI install
story.append(Paragraph('<b>5.5 Instalación de Plugins vía CLI por Incompatibilidad Web</b>', bold_body))
story.append(Paragraph(
    'Debido a timeouts en el navegador causados por la versión Alpha 5.3dev y la velocidad '
    'de conexión, se optó por ejecutar el upgrade de la base de datos directamente desde '
    'la terminal del contenedor Docker, lo que garantizó la instalación completa '
    'de los 490 plugins sin interrupciones:', body_style))
story.append(Paragraph(
    'docker exec moodle-moodle-1 php /var/www/html/admin/cli/upgrade.php '
    '--non-interactive --allow-unstable', code_style))

img_block(story, 'rId22', 'Ejecución del upgrade de plugins vía CLI dentro del contenedor')
img_block(story, 'rId23', 'Proceso de instalación de los 490 plugins - completado exitosamente')

# ── 5.6 Final access
story.append(Paragraph('<b>5.6 Acceso y Configuración Final de Moodle</b>', bold_body))
story.append(Paragraph(
    'Completada la instalación, se accedió al sistema con las credenciales de administrador '
    'configuradas vía CLI (usuario: admin). Se verificó el correcto funcionamiento '
    'del dashboard de Moodle 5.3dev con todos los módulos activos.',
    body_style))

img_block(story, 'rId24', 'Pantalla de inicio de sesión de Moodle - login exitoso del administrador')
img_block(story, 'rId25', 'Dashboard principal de Moodle 5.3dev - instalación completada')
img_block(story, 'rId26', 'Configuración del sitio Moodle - panel de administración')

# ── 5.7 DB Tables
story.append(Paragraph('<b>5.7 Verificación de Tablas en la Base de Datos</b>', bold_body))
story.append(Paragraph(
    'Se verificó el número de tablas creadas en la base de datos moodle mediante '
    'consulta directa a MariaDB, confirmando la instalación completa:', body_style))
story.append(Paragraph(
    "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='moodle';",
    code_style))
story.append(Paragraph('<b>Resultado: 490 tablas creadas exitosamente.</b>', bold_body))

# Docker ps summary table
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph('<b>Estado final de los contenedores (docker compose ps):</b>', bold_body))
ps_data = [
    [Paragraph('<b>NAME</b>', caption_style), Paragraph('<b>IMAGE</b>', caption_style),
     Paragraph('<b>SERVICE</b>', caption_style), Paragraph('<b>PORTS</b>', caption_style),
     Paragraph('<b>STATUS</b>', caption_style)],
    ['moodle-db-1',        'mariadb:10.11',      'db',         '3306/tcp',           'Up'],
    ['moodle-moodle-1',    'moodle-moodle',      'moodle',     '0.0.0.0:8080->80',   'Up'],
    ['moodle-phpmyadmin-1','phpmyadmin:latest',  'phpmyadmin', '0.0.0.0:8081->80',   'Up'],
]
ps_table = Table(ps_data, colWidths=[4*cm, 3.5*cm, 2.5*cm, 3.5*cm, 1.5*cm])
ps_table.setStyle(TableStyle([
    ('BACKGROUND',   (0,0), (-1,0), colors.HexColor('#333333')),
    ('TEXTCOLOR',    (0,0), (-1,0), colors.white),
    ('FONTNAME',     (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE',     (0,0), (-1,-1), 8),
    ('ALIGN',        (0,0), (-1,-1), 'CENTER'),
    ('ROWBACKGROUNDS',(0,1),(-1,-1), [colors.HexColor('#F9F9F9'), colors.white]),
    ('GRID',         (0,0), (-1,-1), 0.5, colors.grey),
    ('TOPPADDING',   (0,0), (-1,-1), 4),
    ('BOTTOMPADDING',(0,0), (-1,-1), 4),
]))
story.append(ps_table)

# ── 6. RESULTADOS ─────────────────────────────────────────────────────────────
section(story, 6, 'RESULTADOS OBTENIDOS')
resultados = [
    '• Se construyó exitosamente una imagen Docker personalizada de PHP 8.3-Apache con todas las extensiones requeridas por Moodle 5.x.',
    '• Se levantaron 3 contenedores Docker funcionales: MariaDB 10.11, Moodle 5.3dev y PHPMyAdmin.',
    '• Se completó la instalación de Moodle 5.3dev (Build: 20260420) con 490 tablas creadas en la base de datos.',
    '• Se instalaron exitosamente todos los plugins estándar del núcleo de Moodle mediante CLI.',
    '• Se accedió correctamente al sistema Moodle con la cuenta de administrador configurada.',
    '• El entorno local queda disponible en http://localhost:8080 para uso académico.',
]
for r in resultados:
    story.append(Paragraph(r, body_style))

# ── 7. CONCLUSIONES ───────────────────────────────────────────────────────────
section(story, 7, 'CONCLUSIONES')
conclusiones = [
    '• Docker Desktop con WSL2 proporciona un entorno de virtualización eficiente en Windows, '
      'permitiendo ejecutar Moodle con rendimiento comparable a un servidor Linux nativo.',
    '• Moodle 5.x introduce cambios arquitectónicos significativos respecto a versiones anteriores, '
      'especialmente el directorio /public, que requieren ajustes en la configuración de Apache.',
    '• El uso de docker-compose simplifica notablemente la gestión de aplicaciones multi-servicio, '
      'garantizando la comunicación interna entre contenedores mediante redes bridge.',
    '• La instalación vía CLI (upgrade.php --allow-unstable) resultó más confiable que el instalador '
      'web para versiones Alpha, evitando timeouts de HTTP en instalaciones con muchos plugins.',
    '• MariaDB 10.11 LTS ofrece plena compatibilidad con Moodle, siendo la opción recomendada '
      'para entornos de desarrollo y producción.',
]
for c in conclusiones:
    story.append(Paragraph(c, body_style))

# ── 8. RECOMENDACIONES ────────────────────────────────────────────────────────
section(story, 8, 'RECOMENDACIONES')
recomendaciones = [
    '• Para entornos de producción, utilizar una versión estable de Moodle (no Alpha/dev) '
      'para garantizar la estabilidad y el soporte oficial.',
    '• Asignar al menos 4 GB de RAM al backend WSL2 de Docker para evitar problemas de '
      'rendimiento durante la instalación de plugins.',
    '• Configurar la opción zend.exception_ignore_args=On en el archivo php.ini del '
      'contenedor para cumplir con las recomendaciones de seguridad de Moodle.',
    '• Ejecutar docker compose build --no-cache al actualizar el Dockerfile para '
      'asegurar que los cambios se apliquen correctamente.',
    '• Realizar respaldos periódicos del directorio ./db (datos de MariaDB) y ./moodledata '
      'para proteger los datos del sistema.',
    '• En entornos productivos, configurar HTTPS mediante un proxy inverso (nginx/traefik) '
      'para cumplir con los requisitos de seguridad de Moodle.',
]
for r in recomendaciones:
    story.append(Paragraph(r, body_style))

# ── Build ─────────────────────────────────────────────────────────────────────
doc.build(story)
print(f'PDF generado: {OUT}')

import os
size = os.path.getsize(OUT) / (1024*1024)
print(f'Tamaño: {size:.2f} MB')
