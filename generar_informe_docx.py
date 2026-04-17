from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
from PIL import Image as PILImage

BASE = 'C:/Users/jeffe/Documents/PAO7/Eva_s/PracticaInstalacion'
IMGS = BASE + '/capturas_imgs2'
OUT  = BASE + '/Informe_Practica_JeffersonJordan.docx'
LOGO = BASE + '/logo_facultad_Fie.jpg'

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin   = Cm(2.5)
    section.right_margin  = Cm(2.5)

# ── Helpers ───────────────────────────────────────────────────────────────────
def set_font(run, size=11, bold=False, italic=False, color=None):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)

def heading(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after  = Pt(4)
    run = p.add_run(text)
    set_font(run, size=12 if level==1 else 11, bold=True)
    return p

def body(text, bold=False, italic=False, code=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(text)
    if code:
        run.font.name = 'Courier New'
        set_font(run, size=9)
        p.paragraph_format.left_indent = Cm(0.8)
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), 'F4F4F4')
        p._p.get_or_add_pPr().append(shd)
    else:
        set_font(run, size=11, bold=bold, italic=italic)
    return p

def caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(f'Figura: {text}')
    set_font(run, size=9, italic=True)

def add_image(rel_id, cap, max_w=14):
    path = f'{IMGS}/{rel_id}.png'
    if not os.path.exists(path):
        body(f'[Imagen no disponible: {rel_id}]', italic=True)
        return
    try:
        with PILImage.open(path) as im:
            pw, ph = im.size
        ratio = (max_w * 96 / 2.54) / pw
        w_cm = max_w
        h_cm = (ph * ratio) * 2.54 / 96
        if h_cm > 9:
            h_cm = 9
            w_cm = (pw * (9 * 96 / 2.54) / ph) * 2.54 / 96
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(path, width=Cm(w_cm))
        caption(cap)
    except Exception as e:
        body(f'[Error cargando imagen {rel_id}: {e}]', italic=True)

def hr():
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '4')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '000000')
    pBdr.append(bottom)
    pPr.append(pBdr)

def section_title(num, title):
    doc.add_paragraph()
    heading(f'{num}.  {title}')
    hr()

# ── HEADER ────────────────────────────────────────────────────────────────────
table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.columns[0].width = Cm(3)
table.columns[1].width = Cm(11)
table.columns[2].width = Cm(3)

# Left logo
c0 = table.cell(0, 0)
c0.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
p0 = c0.paragraphs[0]
p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
if os.path.exists(LOGO):
    p0.add_run().add_picture(LOGO, width=Cm(2.5))

# Center text
c1 = table.cell(0, 1)
c1.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
for txt, sz, bold in [
    ('ESCUELA SUPERIOR POLITÉCNICA DE CHIMBORAZO', 13, True),
    ('FACULTAD DE INFORMÁTICA Y ELECTRÓNICA', 11, True),
    ('CARRERA DE INGENIERÍA EN SISTEMAS', 11, True),
]:
    p = c1.add_paragraph(txt)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.runs[0]
    set_font(run, size=sz, bold=bold)

# Right logo
c2 = table.cell(0, 2)
c2.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
p2 = c2.paragraphs[0]
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
if os.path.exists(LOGO):
    p2.add_run().add_picture(LOGO, width=Cm(2.5))

doc.add_paragraph()

for txt in [
    'GUÍA DE LABORATORIO DE ADMINISTRACIÓN DE INFRAESTRUCTURA TECNOLÓGICA',
    'PARALELO: 1',
    'PRÁCTICA No. 3 - INSTALACIÓN DE MOODLE CON DOCKER',
]:
    p = doc.add_paragraph(txt)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(p.runs[0], size=11, bold=True)

doc.add_paragraph()

# ── 1. DATOS GENERALES ────────────────────────────────────────────────────────
section_title(1, 'DATOS GENERALES')

t = doc.add_table(rows=3, cols=4)
t.columns[0].width = Cm(4.5)
t.columns[1].width = Cm(5.5)
t.columns[2].width = Cm(4.5)
t.columns[3].width = Cm(3)

def cell_text(cell, text, bold=False):
    p = cell.paragraphs[0]
    run = p.add_run(text)
    set_font(run, size=11, bold=bold)

cell_text(t.cell(0,0), 'NOMBRE:', bold=True)
cell_text(t.cell(0,1), 'Jefferson Jahyr Jordan Cabrera')
cell_text(t.cell(0,2), 'CÓDIGO:', bold=True)
cell_text(t.cell(0,3), '7343')
cell_text(t.cell(1,0), 'GRUPO No.:', bold=True)
cell_text(t.cell(1,1), 'No aplica')
cell_text(t.cell(2,0), 'FECHA DE REALIZACIÓN:', bold=True)
cell_text(t.cell(2,1), '16/04/2026')
cell_text(t.cell(2,2), 'FECHA DE ENTREGA:', bold=True)
cell_text(t.cell(2,3), '16/04/2026')

doc.add_paragraph()

# ── 2. OBJETIVO ───────────────────────────────────────────────────────────────
section_title(2, 'OBJETIVO')
body('Implementar Moodle 5.3dev en un entorno local mediante Docker Desktop con WSL2, '
     'construyendo una imagen personalizada de PHP 8.3-Apache, integrando MariaDB 10.11 '
     'como motor de base de datos y PHPMyAdmin como herramienta de administración, '
     'con el fin de disponer de una plataforma LMS funcional lista para configuración '
     'académica, garantizando la correcta instalación de los 490 plugins del núcleo de Moodle.')

# ── 3. INSTRUCCIONES ──────────────────────────────────────────────────────────
section_title(3, 'INSTRUCCIONES')
for inst in [
    '1. Instalar Docker Desktop con soporte WSL2 y Git para Windows.',
    '2. Crear la estructura de carpetas del proyecto en C:\\moodle-docker.',
    '3. Clonar el repositorio oficial de Moodle con git clone.',
    '4. Crear el archivo Dockerfile con PHP 8.3-Apache y todas las extensiones requeridas.',
    '5. Crear el archivo docker-compose.yml con los servicios: db, moodle y phpmyadmin.',
    '6. Definir las variables de entorno en el archivo .env.',
    '7. Construir la imagen con docker compose build --no-cache.',
    '8. Levantar los contenedores con docker compose up -d.',
    '9. Acceder a http://localhost:8080 y completar el instalador web de Moodle.',
    '10. Configurar la base de datos, verificar plugins y completar la instalación.',
    '11. Crear la cuenta de administrador y verificar el funcionamiento del sitio.',
]:
    body(inst)

# ── 4. MARCO TEÓRICO ──────────────────────────────────────────────────────────
section_title(4, 'MARCO TEÓRICO')
body('Docker y Contenedores', bold=True)
body('Docker es una plataforma de virtualización a nivel de sistema operativo que permite '
     'empaquetar aplicaciones y sus dependencias en contenedores ligeros y portables. '
     'Docker Desktop en Windows utiliza WSL2 como backend, proporcionando rendimiento nativo '
     'de Linux. Docker Compose permite definir y gestionar aplicaciones multi-contenedor '
     'mediante un archivo YAML declarativo.')

body('Moodle', bold=True)
body('Moodle (Modular Object-Oriented Dynamic Learning Environment) es un sistema de gestión '
     'del aprendizaje (LMS) de código abierto desarrollado en PHP. La versión 5.x introduce '
     'una estructura de directorio pública (/public) que separa los archivos accesibles por el '
     'servidor web del núcleo de la aplicación. Requiere PHP 8.3+, MariaDB/MySQL y Apache.')

body('MariaDB', bold=True)
body('MariaDB es un sistema de gestión de bases de datos relacional derivado de MySQL. '
     'La versión 10.11 es LTS (Long Term Support). Moodle requiere la codificación utf8mb4 '
     'con cotejamiento utf8mb4_unicode_ci para soporte completo de caracteres Unicode.')

body('PHPMyAdmin', bold=True)
body('PHPMyAdmin es una herramienta web de administración de bases de datos MySQL/MariaDB '
     'que permite gestionar bases de datos, tablas y usuarios a través de interfaz gráfica, '
     'facilitando la verificación del estado de la instalación.')

# ── 5. ACTIVIDADES ────────────────────────────────────────────────────────────
section_title(5, 'ACTIVIDADES')

body('5.1 Requisitos Previos y Estructura del Proyecto', bold=True)
body('Se verificó la instalación de Docker Desktop con WSL2 habilitado y Git. '
     'Se creó la estructura de carpetas en C:\\moodle-docker y se descargó el '
     'código fuente de Moodle desde el repositorio oficial:')
body('git clone https://github.com/moodle/moodle.git moodle', code=True)
add_image('rId6', 'Verificación de Docker Desktop y estructura del proyecto')
add_image('rId7', 'Clonación del repositorio oficial de Moodle')

body('5.2 Configuración del Dockerfile y docker-compose.yml', bold=True)
body('Se creó el Dockerfile con imagen base PHP 8.3-Apache, instalando todas las '
     'extensiones requeridas por Moodle 5.x: mysqli, pdo_mysql, intl, zip, gd, soap, '
     'exif, opcache, xsl y sodium. El docker-compose.yml define tres servicios: '
     'db (MariaDB 10.11), moodle y phpmyadmin.')
add_image('rId8', 'Contenido del Dockerfile personalizado para Moodle 5.x')
add_image('rId9', 'Archivo docker-compose.yml con los tres servicios definidos')

body('5.3 Construcción y Levantamiento de Contenedores', bold=True)
body('Se ejecutaron los siguientes comandos en PowerShell:')
for cmd in ['cd C:\\moodle-docker', 'docker compose build --no-cache',
            'docker compose up -d', 'docker compose ps']:
    body(cmd, code=True)
add_image('rId10', 'Proceso de construcción de la imagen Docker')
add_image('rId11', 'Contenedores levantados - docker compose ps (3 servicios UP)')

body('5.4 Instalación de Moodle vía Navegador Web', bold=True)
body('Se accedió a http://localhost:8080. Moodle detectó el archivo config.php '
     'y redirigió al instalador web donde se realizaron las configuraciones necesarias.')
add_image('rId12', 'Apertura de localhost:8080 - Pantalla inicial del instalador Moodle')
add_image('rId13', 'Confirmación de rutas del sistema de archivos de Moodle')
add_image('rId14', 'Primera complicación durante la instalación - error detectado')
add_image('rId15', 'Selección del driver MariaDB para la conexión a la base de datos')
add_image('rId16', 'Configuración de la base de datos: host=db, BD=moodle, usuario=moodleuser')
add_image('rId17', 'Segunda complicación - resolución de credenciales de acceso')
add_image('rId18', 'Pase exitoso de la verificación de conexión a la base de datos')
add_image('rId19', 'Comprobaciones del servidor - todos los requisitos OK')
add_image('rId20', 'Chequeo de plugins - parte 1')
add_image('rId21', 'Chequeo de plugins - parte 2')

body('5.5 Instalación de Plugins vía CLI', bold=True)
body('Debido a timeouts en el navegador causados por la versión Alpha 5.3dev, se ejecutó '
     'el upgrade directamente desde la terminal del contenedor Docker:')
body('docker exec moodle-moodle-1 php /var/www/html/admin/cli/upgrade.php --non-interactive --allow-unstable', code=True)
add_image('rId22', 'Ejecución del upgrade de plugins vía CLI dentro del contenedor')
add_image('rId23', 'Proceso de instalación de los 490 plugins - completado exitosamente')

body('5.6 Acceso y Configuración Final de Moodle', bold=True)
body('Completada la instalación, se accedió al sistema con las credenciales de administrador. '
     'Se verificó el correcto funcionamiento del dashboard de Moodle 5.3dev.')
add_image('rId24', 'Pantalla de inicio de sesión de Moodle - login exitoso del administrador')
add_image('rId25', 'Dashboard principal de Moodle 5.3dev - instalación completada')
add_image('rId26', 'Configuración del sitio Moodle - panel de administración')

body('5.7 Verificación de Tablas en la Base de Datos', bold=True)
body("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='moodle';", code=True)
body('Resultado: 490 tablas creadas exitosamente en la base de datos moodle.', bold=True)

doc.add_paragraph()
body('Estado final de los contenedores (docker compose ps):', bold=True)
t2 = doc.add_table(rows=4, cols=5)
t2.style = 'Table Grid'
headers = ['NAME', 'IMAGE', 'SERVICE', 'PORTS', 'STATUS']
rows_data = [
    ['moodle-db-1',         'mariadb:10.11',     'db',         '3306/tcp',         'Up'],
    ['moodle-moodle-1',     'moodle-moodle',     'moodle',     '0.0.0.0:8080->80', 'Up'],
    ['moodle-phpmyadmin-1', 'phpmyadmin:latest', 'phpmyadmin', '0.0.0.0:8081->80', 'Up'],
]
for i, h in enumerate(headers):
    cell = t2.cell(0, i)
    run = cell.paragraphs[0].add_run(h)
    set_font(run, size=9, bold=True)
for r, row in enumerate(rows_data, start=1):
    for c, val in enumerate(row):
        run = t2.cell(r, c).paragraphs[0].add_run(val)
        set_font(run, size=9)

# ── 6. RESULTADOS ─────────────────────────────────────────────────────────────
section_title(6, 'RESULTADOS OBTENIDOS')
for r in [
    '• Se construyó exitosamente una imagen Docker personalizada de PHP 8.3-Apache con todas las extensiones requeridas por Moodle 5.x.',
    '• Se levantaron 3 contenedores Docker funcionales: MariaDB 10.11, Moodle 5.3dev y PHPMyAdmin.',
    '• Se completó la instalación de Moodle 5.3dev (Build: 20260420) con 490 tablas creadas en la base de datos.',
    '• Se instalaron exitosamente todos los plugins estándar mediante CLI (--allow-unstable).',
    '• Se accedió correctamente al sistema Moodle con la cuenta de administrador configurada.',
    '• El entorno local queda disponible en http://localhost:8080 para uso académico.',
]:
    body(r)

# ── 7. CONCLUSIONES ───────────────────────────────────────────────────────────
section_title(7, 'CONCLUSIONES')
for c in [
    '• Docker Desktop con WSL2 proporciona un entorno eficiente en Windows para ejecutar Moodle con rendimiento comparable a un servidor Linux nativo.',
    '• Moodle 5.x introduce cambios arquitectónicos como el directorio /public que requieren ajustes específicos en la configuración de Apache.',
    '• Docker Compose simplifica la gestión de aplicaciones multi-servicio garantizando la comunicación interna entre contenedores.',
    '• La instalación vía CLI resultó más confiable que el instalador web para versiones Alpha, evitando timeouts de HTTP.',
    '• MariaDB 10.11 LTS ofrece plena compatibilidad con Moodle y es la opción recomendada para entornos de desarrollo.',
]:
    body(c)

# ── 8. RECOMENDACIONES ────────────────────────────────────────────────────────
section_title(8, 'RECOMENDACIONES')
for r in [
    '• Para entornos de producción, utilizar una versión estable de Moodle (no Alpha/dev) para garantizar estabilidad y soporte oficial.',
    '• Asignar al menos 4 GB de RAM al backend WSL2 de Docker para evitar problemas de rendimiento durante la instalación.',
    '• Configurar zend.exception_ignore_args=On en php.ini para cumplir las recomendaciones de seguridad de Moodle.',
    '• Ejecutar docker compose build --no-cache al actualizar el Dockerfile para asegurar que los cambios se apliquen.',
    '• Realizar respaldos periódicos del directorio ./db y ./moodledata para proteger los datos del sistema.',
    '• En entornos productivos, configurar HTTPS mediante un proxy inverso para cumplir los requisitos de seguridad de Moodle.',
]:
    body(r)

doc.save(OUT)
print(f'DOCX generado: {OUT}')
import os
print(f'Tamaño: {os.path.getsize(OUT)/1024/1024:.2f} MB')
