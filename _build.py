# Generates index.html (English) and es/index.html (Spanish) from one template.
# Run: python _build.py
import os

STORE = 'https://chromewebstore.google.com/detail/hflghkalnkgcmkpppfkpddelokimodag'
EMAIL = 'support@getferry.net'
YOUTUBE = 'https://www.youtube.com/watch?v=90Kfis7dQIQ'

def svg(body, stroke='currentColor', width='1.8'):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

BARCO = '<path d="M4 14h16l-2.2 4.2a2 2 0 0 1-1.8 1.1H8a2 2 0 0 1-1.8-1.1z"/><path d="M7 14V9.5h8.5L18 14"/><path d="M10 9.5V6.5h3"/>'
CARPETA = '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'
CHAT = '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>'
DOC = '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/>'
ZIP = '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M12 3v2M12 7v2M12 11v2"/><rect x="10" y="14" width="4" height="4" rx="1"/>'
ESTRELLA = '<path d="M12 3l2.2 4.6 5 .7-3.6 3.5.9 5L12 14.5 7.5 16.8l.9-5L4.8 8.3l5-.7z"/>'
PERSONA = '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'
OK = '<path d="M5 12.5l4.5 4.5L19 7.5"/>'
NO = '<path d="M7 7l10 10M17 7L7 17"/>'
FLECHA = '<path d="M5 12h14M13 6l6 6-6 6"/>'
ESCUDO = '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'
OJO_NO = '<path d="M3 3l18 18"/><path d="M10.6 5.1A10 10 0 0 1 12 5c5 0 9 4.5 10 7a13 13 0 0 1-2.6 3.7M6.6 6.6C4.3 8 2.7 10.2 2 12c1 2.5 5 7 10 7a9.6 9.6 0 0 0 4.4-1.1"/><path d="M9.9 9.9a3 3 0 0 0 4.2 4.2"/>'
RELOJ = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
LLAVE = '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>'

T = {
 'en': dict(
  lang='en', base='', other='es/', other_lang='es', other_name='Español', privacy='privacy.html', canon='https://getferry.net/',
  title='Ferry: move Claude projects, chats and memory to another account',
  desc='Ferry is a Chrome extension with a free plan that moves your Claude projects, chats and memory from one claude.ai account to another. Not affiliated with Anthropic.',
  skip='Skip to content', nav_how='How it works', nav_priv='Privacy', nav_faq='FAQ', add='Add to Chrome',
  chips=['Free plan', 'No sign-up', 'Runs in your browser'],
  h1='Move your Claude projects to another account',
  lead='Projects, chats and memory, between any two claude.ai accounts, even with different emails. Personal, work or school. You pick exactly what comes along.',
  cta='Add to Chrome for free', see='See how it works',
  vid_h='See it in 30 seconds', vid_label='Ferry moving a Claude account to another one, 30-second video without sound', vid_yt='Watch it step by step on YouTube',
  c1='Product launch is now in your work account', c1s='Just now',
  c2='42 chats saved, 12 brought in', c2s='The rest stay in your ZIP',
  c3='Project memory added as CONTEXT.md',
  legal='Independent tool, not affiliated with Anthropic.',
  cmp_h='Stop rebuilding projects by hand', cmp_p='Claude only merges a personal account into a work one when both use the same email, and then it moves everything. Any other move meant doing it piece by piece.',
  hand_h='By hand', hand=['Download every file, one by one', 'Copy and paste the instructions', 'Create the project again from scratch', 'Paste old chats back in, one at a time', 'Lose what Claude remembered'],
  ferry_h='With Ferry', ferry=['Save the whole project as one ZIP', 'Log in to the other account', 'Bring it in with one click', 'Memory comes along as CONTEXT.md'],
  how_h='Three steps', how_p='Ferry opens in a side panel next to claude.ai, so you never leave the page.',
  s1h='Take it from the old account', s1='Pick a project or any chat and save it. You get one ZIP file with everything inside.',
  s1a='Product launch', s1b='Yesterday', s1c='Thesis research', s1d='3 days ago', s1btn='Save "Product launch"',
  s2h='Switch accounts', s2='Log in to claude.ai with the account you want to move to.',
  s2a='Personal', s2am='you@gmail.com', s2b='Work', s2bm='you@company.com',
  s3h='Bring it in', s3='Open Ferry again, choose the file and pick what to include. Then one click.',
  s3a='Instructions', s3b='Files', s3bn='6', s3c='Chats', s3cn='12 of 42', s3btn='Bring project',
  what_h='What comes with you', what_p='Ferry recreates the project as a private project in the new account.',
  w1h='Projects', w1='Instructions, knowledge files, project memory and the chats inside.',
  w2h='Single chats', w2='Search every chat, in a project or not, and continue it in the other account with its original title.',
  w3h='Account memory', w3tag='Optional', w3='What Claude remembers about you. Off by default, so personal details stay out of a work account.',
  priv_h='No servers in the middle', priv_p='Ferry runs in your browser. Your data goes from claude.ai to your computer and back, and nowhere else.',
  p1h='Nothing to sign up for', p1='Ferry uses the claude.ai session you already have. There is no Ferry account.',
  p2h='No tracking', p2='The extension has no analytics and no ads. Your data is never sold or shared.',
  p3h='Only your projects', p3='Ferry lists the projects you created, never ones other people in your organization shared with you.',
  priv_link='Read the privacy policy',
  faq_h='Questions',
  faq=[
   ('Is Ferry made by Anthropic?', 'No. Ferry is an independent tool. It is not made, endorsed or supported by Anthropic. Claude is a trademark of Anthropic.'),
   ('Is it free?', 'There is a free plan: 10 chats and 2 projects in total, plus your memory, with no sign-up. Pro removes the limits and adds automatic backup for $3 a month or $24 a year, with a 7-day refund. Pro is not on sale yet: if you reach the free limit, leave your email in Ferry and use Pro for free until it launches.'),
   ("Doesn't Claude already do this?", 'Only in one case: when you join a Team or Enterprise plan with the same email as your personal account, Claude can move that whole account into it. It cannot move between different emails, from a work account to a personal one, or between two personal accounts, and you cannot choose what moves. Ferry handles all of those.'),
   ('Which accounts does it work with?', 'Any claude.ai account you can log in to in Chrome. Ferry works on the claude.ai website, not inside the desktop or mobile apps.'),
   ('Does it move what Claude remembers?', 'Project memory comes as a CONTEXT.md file in the new project, so Claude can read it from the first chat. Account memory is optional and comes as an ABOUT-ME.md file.'),
   ('Why not bring every chat into the project?', 'Projects have a size limit and long chats fill it quickly. Ferry ticks the recommended items and shows the size before you import. Every chat stays saved in the ZIP file.'),
   ('Which browsers are supported?', 'Chrome. Other Chromium browsers such as Edge or Brave may work, but they are not tested yet.'),
   ('Will it keep working?', 'Ferry uses the same pages claude.ai uses. If claude.ai changes, a feature may stop working until Ferry is updated.'),
  ],
  nav_pro='Whole account', nav_backup='Pro', nav_teams='Teams', nav_menu='Menu',
  zip_name='ferry-account-alex.zip', zip_size='4.3 MB', zip_proj='projects/', zip_p1d='instructions, files, memory and chats',
  zip_chatsd='307 chats in Markdown', zip_mem='memory/', zip_memd='what Claude knows about you', zip_leeme='README.md',
  pro_tag='New', pro_h='Move your whole account at once', pro_p='Save your whole Claude account in one file and bring it to another account, even one with a different email. Your projects arrive complete, and you choose which chats to keep using there.',
  pro_items=['All your projects, with their instructions, files and memory', 'Every chat saved in the file, and the ones you choose ready to continue', 'Your memory, if you want it'],
  pro_price='Free', pro_price_note='up to 10 chats and 2 projects. As many as you like with Pro.', pro_buy='Add to Chrome for free', pro_free="Chats arrive as new chats with the old conversation attached: Claude doesn't let anyone recreate old chats exactly as they were.",
  pro_soon='It is not ready yet. Leave your email and you will be the first to get it, with an early-bird discount.',
  pro_label='Your email', pro_ph='you@example.com', pro_btn='Notify me', pro_note='One email when it is ready. Nothing else.',
  pro_ok="You're on the list. Thanks!", pro_err='That did not work. Check the email or write to support@getferry.net.',
  teams_tag='For teams', teams_h='Moving several people at your company?',
  teams_p='When a team changes Claude accounts (a new Team or Enterprise plan, a merger, people leaving), every person has projects and chats they do not want to lose. Tell me about your case and I will help you move everyone.',
  teams_size='How many people?', teams_sizes=[('2-5', '2 to 5'), ('6-20', '6 to 20'), ('21-100', '21 to 100'), ('100+', 'More than 100')],
  teams_email='Your email', teams_text='Anything else?', teams_opt='optional', teams_ph='Which plan you are moving from and to, and when.',
  teams_btn='Send', teams_note='I reply personally. Your email is only used for that.',
  teams_ok='Thanks! I will write to you soon.', teams_need='Choose how many people you are.', teams_mail='Write a valid email address.',
  teams_err='That did not work. Try again or write to support@getferry.net.',
  final_h='Ready to move your projects?', final_p='Install Ferry and bring your first project over in a couple of minutes.',
  foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy', foot_guide='Guide: move Claude projects', nav_guide='Guide', faq_guide='Read the full guide: how to move Claude projects to another account', guide_url='guides/move-claude-projects-to-another-account/',
 ),
 'es': dict(
  lang='es', base='../', other='../', other_lang='en', other_name='English', privacy='../privacy.html#es', canon='https://getferry.net/es/',
  title='Ferry: mueve proyectos, chats y memoria de Claude a otra cuenta',
  desc='Ferry es una extensión de Chrome con plan gratis que mueve tus proyectos, chats y memoria de Claude de una cuenta de claude.ai a otra. No afiliada a Anthropic.',
  skip='Ir al contenido', nav_how='Cómo funciona', nav_priv='Privacidad', nav_faq='Preguntas', add='Añadir a Chrome',
  chips=['Plan gratis', 'Sin registro', 'Funciona en tu navegador'],
  h1='Lleva tus proyectos de Claude a otra cuenta',
  lead='Proyectos, chats y memoria, entre dos cuentas de claude.ai cualesquiera, aunque tengan correos distintos. Personal, del trabajo o de la universidad. Tú eliges exactamente qué se lleva.',
  cta='Añadir a Chrome gratis', see='Mira cómo funciona',
  vid_h='Míralo en 30 segundos', vid_label='Ferry moviendo una cuenta de Claude a otra, vídeo de 30 segundos sin sonido', vid_yt='Verlo paso a paso en YouTube',
  c1='Product launch ya está en tu cuenta del trabajo', c1s='Ahora mismo',
  c2='42 chats guardados, 12 traídos', c2s='El resto se queda en tu ZIP',
  c3='Memoria del proyecto añadida como CONTEXTO.md',
  legal='Herramienta independiente, no afiliada a Anthropic.',
  cmp_h='Deja de rehacer proyectos a mano', cmp_p='Claude solo une una cuenta personal a una de empresa si las dos usan el mismo correo, y entonces lo mueve todo. Cualquier otro cambio había que hacerlo pieza a pieza.',
  hand_h='A mano', hand=['Descargar los archivos uno a uno', 'Copiar y pegar las instrucciones', 'Crear el proyecto otra vez desde cero', 'Pegar los chats antiguos uno a uno', 'Perder lo que Claude recordaba'],
  ferry_h='Con Ferry', ferry=['Guardar el proyecto entero en un ZIP', 'Entrar en la otra cuenta', 'Traerlo con un clic', 'La memoria llega como CONTEXTO.md'],
  how_h='Tres pasos', how_p='Ferry se abre en un panel lateral junto a claude.ai, así que no sales de la página.',
  s1h='Llévatelo de la cuenta antigua', s1='Elige un proyecto o cualquier chat y guárdalo. Obtienes un único ZIP con todo dentro.',
  s1a='Product launch', s1b='Ayer', s1c='Thesis research', s1d='Hace 3 días', s1btn='Guardar "Product launch"',
  s2h='Cambia de cuenta', s2='Entra en claude.ai con la cuenta a la que quieres moverlo.',
  s2a='Personal', s2am='tu@gmail.com', s2b='Trabajo', s2bm='tu@empresa.com',
  s3h='Tráelo', s3='Abre Ferry otra vez, elige el archivo y marca qué incluir. Luego, un clic.',
  s3a='Instrucciones', s3b='Archivos', s3bn='6', s3c='Chats', s3cn='12 de 42', s3btn='Traer proyecto',
  what_h='Lo que viaja contigo', what_p='Ferry vuelve a crear el proyecto como proyecto privado en la cuenta nueva.',
  w1h='Proyectos', w1='Instrucciones, archivos de conocimiento, memoria del proyecto y sus chats.',
  w2h='Chats sueltos', w2='Busca cualquier chat, esté o no en un proyecto, y síguelo en la otra cuenta con su título original.',
  w3h='Memoria de la cuenta', w3tag='Opcional', w3='Lo que Claude recuerda de ti. Viene desmarcada, para que tus datos personales no acaben en la cuenta del trabajo.',
  priv_h='Sin servidores de por medio', priv_p='Ferry funciona en tu navegador. Tus datos van de claude.ai a tu ordenador y de vuelta, y a ningún otro sitio.',
  p1h='Sin registrarte', p1='Ferry usa la sesión de claude.ai que ya tienes. No existe una cuenta de Ferry.',
  p2h='Sin seguimiento', p2='La extensión no lleva analíticas ni anuncios. Tus datos nunca se venden ni se comparten.',
  p3h='Solo tus proyectos', p3='Ferry muestra los proyectos que creaste tú, nunca los que otras personas de tu organización comparten contigo.',
  priv_link='Leer la política de privacidad',
  faq_h='Preguntas',
  faq=[
   ('¿Ferry es de Anthropic?', 'No. Ferry es una herramienta independiente. No está hecha, respaldada ni soportada por Anthropic. Claude es una marca de Anthropic.'),
   ('¿Es gratis?', 'Hay un plan gratis: 10 chats y 2 proyectos en total, más tu memoria, sin registrarte. Pro quita los límites y añade la copia automática por 3 € al mes o 24 € al año, con devolución en 7 días. Pro todavía no está a la venta: si llegas al límite gratis, deja tu correo en Ferry y usa Pro gratis hasta que salga.'),
   ('¿Claude no hace ya esto?', 'Solo en un caso: si te unes a un plan Team o Enterprise con el mismo correo que tu cuenta personal, Claude puede mover esa cuenta entera allí. No puede mover entre correos distintos, de una cuenta del trabajo a una personal ni entre dos cuentas personales, y no te deja elegir qué se mueve. Ferry hace todo eso.'),
   ('¿Con qué cuentas funciona?', 'Con cualquier cuenta de claude.ai en la que puedas entrar desde Chrome. Ferry funciona en la web de claude.ai, no dentro de las apps de escritorio o móvil.'),
   ('¿Se lleva lo que Claude recuerda?', 'La memoria del proyecto llega como un archivo CONTEXTO.md en el proyecto nuevo, así Claude la puede leer desde el primer chat. La memoria de la cuenta es opcional y llega como un archivo SOBRE-MI.md.'),
   ('¿Por qué no traer todos los chats al proyecto?', 'Los proyectos tienen un límite de tamaño y los chats largos lo llenan rápido. Ferry marca lo recomendado y te enseña el tamaño antes de importar. Todos los chats quedan guardados en el ZIP.'),
   ('¿Qué navegadores funcionan?', 'Chrome. Otros navegadores basados en Chromium, como Edge o Brave, pueden funcionar, pero aún no están probados.'),
   ('¿Seguirá funcionando?', 'Ferry usa las mismas páginas que usa claude.ai. Si claude.ai cambia, alguna función puede dejar de ir hasta que Ferry se actualice.'),
  ],
  nav_pro='Toda la cuenta', nav_backup='Pro', nav_teams='Equipos', nav_menu='Menú',
  zip_name='ferry-cuenta-alex.zip', zip_size='4,3 MB', zip_proj='proyectos/', zip_p1d='instrucciones, archivos, memoria y chats',
  zip_chatsd='307 chats en Markdown', zip_mem='memoria/', zip_memd='lo que Claude sabe de ti', zip_leeme='LEEME.md',
  pro_tag='Nuevo', pro_h='Mueve toda tu cuenta de golpe', pro_p='Guarda toda tu cuenta de Claude en un archivo y tráela a otra cuenta, aunque tenga otro correo. Los proyectos llegan completos y tú eliges qué chats quieres seguir usando allí.',
  pro_items=['Todos tus proyectos, con sus instrucciones, archivos y memoria', 'Todos tus chats guardados en el archivo, y los que elijas listos para seguir', 'Tu memoria, si la quieres'],
  pro_price='Gratis', pro_price_note='hasta 10 chats y 2 proyectos. Todos los que quieras con Pro.', pro_buy='Añadir a Chrome gratis', pro_free='Los chats llegan como chats nuevos con la conversación anterior adjunta: Claude no deja recrear los chats antiguos tal cual.',
  pro_soon='Todavía no está listo. Déjanos tu correo y serás el primero en tenerlo, con descuento de lanzamiento.',
  pro_label='Tu correo', pro_ph='tu@ejemplo.com', pro_btn='Avisarme', pro_note='Un único correo cuando esté listo. Nada más.',
  pro_ok='¡Ya estás en la lista! Gracias.', pro_err='No ha funcionado. Revisa el correo o escribe a support@getferry.net.',
  teams_tag='Para equipos', teams_h='¿Cambiáis de cuenta varias personas en tu empresa?',
  teams_p='Cuando un equipo cambia de cuenta de Claude (un plan Team o Enterprise nuevo, una fusión, gente que se va), cada persona tiene proyectos y chats que no quiere perder. Cuéntame vuestro caso y te ayudo a mover a todos.',
  teams_size='¿Cuántas personas sois?', teams_sizes=[('2-5', 'De 2 a 5'), ('6-20', 'De 6 a 20'), ('21-100', 'De 21 a 100'), ('100+', 'Más de 100')],
  teams_email='Tu correo', teams_text='¿Algo más?', teams_opt='opcional', teams_ph='De qué plan a qué plan os movéis y cuándo.',
  teams_btn='Enviar', teams_note='Te respondo yo personalmente. Tu correo solo se usa para eso.',
  teams_ok='¡Gracias! Te escribo pronto.', teams_need='Elige cuántas personas sois.', teams_mail='Escribe un correo válido.',
  teams_err='No ha funcionado. Prueba otra vez o escribe a support@getferry.net.',
  final_h='¿Listo para mover tus proyectos?', final_p='Instala Ferry y trae tu primer proyecto en un par de minutos.',
  foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad', foot_guide='Guía: mover proyectos de Claude', nav_guide='Guía', faq_guide='Lee la guía completa: cómo mover proyectos de Claude a otra cuenta', guide_url='guias/mover-proyectos-de-claude-a-otra-cuenta/',
 ),
}

def palabras(texto):
    return ' '.join(f'<span class="palabra" style="--i:{i}">{w}</span>' for i, w in enumerate(texto.split()))

IAS = ['ChatGPT', 'Claude', 'Gemini', 'Copilot', 'Perplexity', 'Grok', 'DeepSeek']

def opciones(t, elegida):
    ops = [f'<option{" selected" if ia == elegida else ""}>{ia}</option>' for ia in IAS]
    ops.append(f'<option value="Other">{t["pro_other"]}</option>')
    return ''.join(ops)

def h2(id_, texto):
    return f'<h2 id="{id_}" data-aparece>{palabras(texto)}</h2>'

def zip_arbol(t):
    # "Whole account" visual: what is inside the ZIP Ferry saves (folder per project, chats, memory, readme)
    car = svg(CARPETA, '#F6C90E', '1.9')
    doc = svg(DOC, '#B9C1C4', '1.9')
    return f'''<div class="zip" aria-hidden="true">
          <div class="zip-cabeza"><span class="zip-ico">{svg(ZIP, '#0F1417', '1.9')}</span><b>{t['zip_name']}</b><small>{t['zip_size']}</small></div>
          <ul class="arbol">
            <li>{car}<span>{t['zip_proj']}</span>
              <ul>
                <li>{car}<span>{t['s1a']}</span><small>{t['zip_p1d']}</small></li>
                <li>{car}<span>{t['s1c']}</span></li>
              </ul></li>
            <li>{car}<span>chats/</span><small>{t['zip_chatsd']}</small></li>
            <li>{car}<span>{t['zip_mem']}</span><small>{t['zip_memd']}</small></li>
            <li>{doc}<span>{t['zip_leeme']}</span></li>
          </ul>
        </div>'''

def tabla_planes(b):
    # Free plan vs Pro, inside the white card of the Pro band
    def celda(v):
        if v is True:
            return f'<td>{svg(OK, "#16803C", "2.6")}<span class="oculto">✓</span></td>'
        if v is False:
            return '<td class="no">–</td>'
        return f'<td>{v}</td>'
    filas = ''.join(f'<tr><th scope="row">{nombre}</th>{celda(gratis)}{celda(pro)}</tr>' for nombre, gratis, pro in b['plan'])
    return (f'<table class="planes"><thead><tr><td></td><th scope="col">{b["plan_free"]}</th>'
            f'<th scope="col">{b["plan_pro"]}</th></tr></thead><tbody>{filas}</tbody></table>')

def banda_backup(b, titulo_h1=False):
    # "Automatic backup · Pro" (not built yet): weekly timeline, price and an email form posting to /api/pro.
    # Used on the landing page (#backup) and on /pro/, the page Ferry's "I'm interested" button opens.
    semanas = ''.join(
        f'<li class="{"hecha" if hecha else "proxima"}"><span class="dia">{dia}</span>'
        f'<span class="estado">{svg(OK, "#16803C", "2.6") if hecha else svg(RELOJ, "#0F1417", "2")}<b>{estado}</b></span><small>{detalle}</small></li>'
        for dia, estado, detalle, hecha in b['semanas'])
    items = ''.join(f'<li>{x}</li>' for x in b['items'])
    cab = f'<h1 id="backup-h">{b["h1"]}</h1>' if titulo_h1 else f'<h2 id="backup-h">{b["h1"]}</h2>'
    return f'''<section class="banda backup" id="backup" aria-labelledby="backup-h">
    <div class="backup-texto">
      <span class="etiqueta etiqueta-oscura">{b['tag']}</span>
      {cab}
      <p>{b['lead']}</p>
    </div>
    <div class="backup-compra">
      {tabla_planes(b)}
      <p class="precio"><b>{b['price']}</b> <span>{b['per']}, {b['alt']}</span></p>
      <p class="reembolso">{b['refund']}</p>
      <form class="aviso-pro" id="aviso-pro" novalidate>
        <p class="aviso-pro-texto">{b['soon']}</p>
        <label for="pro-email">{b['label']}</label>
        <div class="pro-fila">
          <input id="pro-email" name="email" type="email" autocomplete="email" maxlength="254" required aria-required="true">
          <button class="boton boton-oscuro" type="submit">{b['btn']}</button>
        </div>
        <input class="trampa" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <p class="pro-nota" id="pro-estado" role="status" data-ok="{b['ok']}" data-err="{b['err']}">{b['note']}</p>
      </form>
    </div>
    <ol class="semanas" aria-hidden="true">{semanas}</ol>
    <ul class="backup-items">{items}</ul>
  </section>'''

# Script for the automatic backup form. On /pro/ (opened from Ferry with ?v=&de=) it also counts the visit.
JS_BACKUP = '''
(function () {
  var form = document.getElementById('aviso-pro');
  if (!form) return;
  var q = new URLSearchParams(location.search);
  var v = q.get('v') || '';
  var de = ['inicio', 'cuenta', 'guardado'].indexOf(q.get('de')) >= 0 ? q.get('de') : '';
  // Anonymous count of visits from Ferry's "I'm interested" button (only those carry ?v=&de=), once per tab.
  if (v && de) {
    try {
      if (!sessionStorage.getItem('ferry-contado-pro')) {
        sessionStorage.setItem('ferry-contado-pro', '1');
        var cuerpo = JSON.stringify({ tipo: 'pro_view_' + de, version: v });
        if (!(navigator.sendBeacon && navigator.sendBeacon('/api/hit', cuerpo))) fetch('/api/hit', { method: 'POST', body: cuerpo, keepalive: true });
      }
    } catch (e) {}
  }
  var estado = document.getElementById('pro-estado');
  var boton = form.querySelector('button');
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var email = form.email.value.trim();
    if (!email || !form.email.checkValidity()) { estado.textContent = estado.dataset.err; estado.className = 'pro-nota mal'; form.email.focus(); return; }
    boton.disabled = true;
    var datos = { email: email, de: de || 'web', version: v, lang: document.documentElement.lang, website: form.website.value };
    fetch('/api/pro', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(datos) })
      .then(function (r) { return r.json().then(function (d) { if (!r.ok || !d.ok) throw new Error('x'); }); })
      .then(function () { estado.textContent = estado.dataset.ok; estado.className = 'pro-nota bien'; form.email.value = ''; })
      .catch(function () { estado.textContent = estado.dataset.err; estado.className = 'pro-nota mal'; })
      .then(function () { boton.disabled = false; });
  });
})();
'''

def page(t):
    b = t['base']
    bk = P[t['lang']]
    ok_verde = svg(OK, '#16803C', '2.4')
    chips = ''.join(f'<span>{ok_verde}{c}</span>' for c in t['chips'])
    mano = ''.join(f'<li>{svg(NO, "#8A9398", "2")}{x}</li>' for x in t['hand'])
    ferry = ''.join(f'<li>{svg(OK, "#16803C", "2.2")}{x}</li>' for x in t['ferry'])
    check = f'<span class="check">{svg(OK, "#FFFFFF", "3.2")}</span>'
    faq = '\n'.join(f'      <details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    # Sections in the menu, in page order (the menu marks the one on screen)
    menu = [('how', t['nav_how']), ('account', t['nav_pro']), ('backup', t['nav_backup']), ('teams', t['nav_teams']),
            ('privacy', t['nav_priv']), ('faq', t['nav_faq'])]
    enlaces = ''.join(f'<a href="#{i}" data-seccion="{i}">{x}</a>' for i, x in menu) + f'<a href="{t["guides_url"]}">{t["nav_guides"]}</a>'
    tamanos = ''.join(f'<label class="fb-op"><input type="radio" name="tamano" value="{v}"><span>{x}</span></label>' for v, x in t['teams_sizes'])
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{t['canon']}">
<link rel="alternate" hreflang="en" href="https://getferry.net/">
<link rel="alternate" hreflang="es" href="https://getferry.net/es/">
<link rel="alternate" hreflang="x-default" href="https://getferry.net/">
<meta property="og:type" content="website">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="https://getferry.net/img/og.png">
<meta property="og:url" content="{t['canon']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="{b}icon.png">
<link rel="preload" href="{b}fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="landing">
<a class="saltar" href="#contenido">{t['skip']}</a>

<header class="barra">
  <nav aria-label="{'Principal' if t['lang'] == 'es' else 'Main'}">
    <a class="marca" href="./"><span>{svg(BARCO, '#F6C90E', '2')}</span>Ferry</a>
    <div class="enlaces">{enlaces}</div>
    <a class="idioma" href="{t['other']}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_name']}</a>
    <a class="boton boton-oscuro boton-pequeno" href="{STORE}">{t['add']}</a>
    <details class="menu">
      <summary>{t['nav_menu']}</summary>
      <div class="menu-panel">{enlaces}<a href="{t['other']}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_name']}</a></div>
    </details>
  </nav>
</header>

<main class="lienzo">
<div class="portada">
  <div class="anillo anillo-1" aria-hidden="true"></div>
  <div class="anillo anillo-2" aria-hidden="true"></div>
  <div class="anillo anillo-3" aria-hidden="true"></div>
  <div class="brillo" aria-hidden="true"></div>
  <div class="orbita o1" aria-hidden="true">{svg(CARPETA)}</div>
  <div class="orbita o2" aria-hidden="true">{svg(CHAT)}</div>
  <div class="orbita o3" aria-hidden="true">{svg(DOC)}</div>
  <div class="orbita o4" aria-hidden="true">{svg(ESTRELLA)}</div>
  <div class="orbita o5" aria-hidden="true">{svg(ZIP)}</div>
  <div class="orbita o6 acento" aria-hidden="true">{svg(BARCO, '#0F1417', '1.9')}</div>
  <div class="centro" id="contenido">
    <div class="chips">{chips}</div>
    <h1>{palabras(t['h1'])}</h1>
    <p class="entrada">{t['lead']}</p>
    <div class="acciones">
      <a class="boton boton-oscuro" href="{STORE}">{t['cta']}</a>
      <a class="boton boton-claro" href="#video">{t['see']}</a>
    </div>
    <div class="pila" aria-hidden="true">
      <div class="aviso-tarjeta t1"><span class="icono">{svg(BARCO, '#0F1417', '1.9')}</span><span><strong>{t['c1']}</strong><small>{t['c1s']}</small></span></div>
      <div class="aviso-tarjeta t2"><span class="icono">{svg(CHAT)}</span><span><strong>{t['c2']}</strong><small>{t['c2s']}</small></span></div>
      <div class="aviso-tarjeta t3"><span class="icono">{svg(DOC)}</span><span><strong>{t['c3']}</strong></span></div>
    </div>
    <p class="legal">{t['legal']}</p>
  </div>
</div>

  <section class="seccion video" id="video" aria-labelledby="video-h">
    <div class="cabeza">{h2('video-h', t['vid_h'])}</div>
    <video data-aparece width="1600" height="900" poster="{t['base']}img/ferry-demo.jpg" preload="none" muted loop playsinline controls disablepictureinpicture aria-label="{t['vid_label']}">
      <source src="{t['base']}img/ferry-demo.mp4" type="video/mp4">
    </video>
    <p class="video-mas"><a href="{YOUTUBE}" target="_blank" rel="noopener">{t['vid_yt']}</a></p>
  </section>

  <section class="seccion" aria-labelledby="cmp-h">
    <div class="cabeza">{h2('cmp-h', t['cmp_h'])}<p data-aparece style="--retraso:.2s">{t['cmp_p']}</p></div>
    <div class="comparar">
      <div class="lado a-mano" data-aparece><h3>{t['hand_h']}</h3><ul>{mano}</ul></div>
      <div class="lado con-ferry" data-aparece style="--retraso:.15s"><h3>{t['ferry_h']}</h3><ul>{ferry}</ul></div>
    </div>
  </section>

  <section class="banda oscura" id="how" aria-labelledby="how-h">
    <div class="cabeza">{h2('how-h', t['how_h'])}<p data-aparece style="--retraso:.2s">{t['how_p']}</p></div>
    <ol class="pasos">
      <li class="paso" data-aparece><h3>{t['s1h']}</h3><p>{t['s1']}</p>
        <div class="mini" aria-hidden="true">
          <div class="mini-fila"><span class="radio"></span><b>{t['s1a']}</b><small>{t['s1b']}</small></div>
          <div class="mini-fila"><span class="radio" style="border:1.5px solid #9AA3A8"></span>{t['s1c']}<small>{t['s1d']}</small></div>
          <div class="mini-boton">{t['s1btn']}</div>
        </div></li>
      <li class="paso" data-aparece style="--retraso:.12s"><h3>{t['s2h']}</h3><p>{t['s2']}</p>
        <div class="mini" aria-hidden="true">
          <div class="cuentas">
            <div class="cuenta"><b>{t['s2a']}</b><small>{t['s2am']}</small></div>
            {svg(FLECHA, '#0F1417', '2')}
            <div class="cuenta destino"><b>{t['s2b']}</b><small>{t['s2bm']}</small></div>
          </div>
        </div></li>
      <li class="paso" data-aparece style="--retraso:.24s"><h3>{t['s3h']}</h3><p>{t['s3']}</p>
        <div class="mini" aria-hidden="true">
          <div class="mini-fila">{check}{t['s3a']}</div>
          <div class="mini-fila">{check}{t['s3b']}<small>{t['s3bn']}</small></div>
          <div class="mini-fila">{check}{t['s3c']}<small>{t['s3cn']}</small></div>
          <div class="mini-boton">{t['s3btn']}</div>
        </div></li>
    </ol>
  </section>

  <section class="seccion" aria-labelledby="what-h">
    <div class="cabeza">{h2('what-h', t['what_h'])}<p data-aparece style="--retraso:.2s">{t['what_p']}</p></div>
    <div class="carga">
      <article data-aparece><div class="icono">{svg(CARPETA)}</div><h3>{t['w1h']}</h3><p>{t['w1']}</p></article>
      <article data-aparece style="--retraso:.12s"><div class="icono">{svg(CHAT)}</div><h3>{t['w2h']}</h3><p>{t['w2']}</p></article>
      <article data-aparece style="--retraso:.24s"><div class="icono">{svg(PERSONA)}</div><h3>{t['w3h']} <em>{t['w3tag']}</em></h3><p>{t['w3']}</p></article>
    </div>
  </section>

  <section class="banda blanca cuenta-entera" id="account" aria-labelledby="account-h">
    <div class="cuenta-texto">
      <span class="etiqueta">{t['pro_tag']}</span>
      <h2 id="account-h">{t['pro_h']}</h2>
      <p>{t['pro_p']}</p>
      <ul class="pro-lista">{"".join("<li>" + svg(OK, "currentColor", "2.2") + x + "</li>" for x in t["pro_items"])}</ul>
      <div class="cuenta-accion">
        <a class="boton boton-oscuro" href="{STORE}">{t['pro_buy']}</a>
        <p class="precio-libre"><b>{t['pro_price']}</b> {t['pro_price_note']}</p>
      </div>
      <p class="pro-nota">{t['pro_free']}</p>
    </div>
    {zip_arbol(t)}
  </section>

  {banda_backup(bk)}

  <section class="banda oscura equipos" id="teams" aria-labelledby="teams-h">
    <div class="equipos-texto">
      <span class="etiqueta">{t['teams_tag']}</span>
      <h2 id="teams-h">{t['teams_h']}</h2>
      <p>{t['teams_p']}</p>
    </div>
    <form class="fb-form equipos-form" id="equipo" novalidate>
      <fieldset>
        <legend>{t['teams_size']}</legend>
        <div class="fb-ops">{tamanos}</div>
      </fieldset>
      <label for="eq-email">{t['teams_email']}</label>
      <input id="eq-email" name="email" type="email" autocomplete="email" maxlength="254" required aria-required="true">
      <label for="eq-texto">{t['teams_text']} <span class="fb-opc">({t['teams_opt']})</span></label>
      <textarea id="eq-texto" name="texto" rows="2" maxlength="2000" placeholder="{t['teams_ph']}"></textarea>
      <input class="trampa" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="fb-envio">
        <button class="boton boton-oscuro" type="submit">{t['teams_btn']}</button>
        <p class="pro-nota" id="eq-estado" role="status" data-ok="{t['teams_ok']}" data-err="{t['teams_err']}" data-need="{t['teams_need']}" data-mail="{t['teams_mail']}">{t['teams_note']}</p>
      </div>
    </form>
  </section>

  <section class="seccion" id="privacy" aria-labelledby="priv-h">
    <div class="privada">
      <div class="cabeza">{h2('priv-h', t['priv_h'])}<p data-aparece style="--retraso:.2s">{t['priv_p']}</p></div>
      <div class="privada-grid">
        <div data-aparece>{svg(LLAVE)}<h3>{t['p1h']}</h3><p>{t['p1']}</p></div>
        <div data-aparece style="--retraso:.12s">{svg(OJO_NO)}<h3>{t['p2h']}</h3><p>{t['p2']}</p></div>
        <div data-aparece style="--retraso:.24s">{svg(ESCUDO)}<h3>{t['p3h']}</h3><p>{t['p3']}</p></div>
      </div>
      <a class="enlace" href="{t['privacy']}">{t['priv_link']}</a>
    </div>
  </section>

  <section class="seccion" id="faq" aria-labelledby="faq-h">
    <div class="cabeza">{h2('faq-h', t['faq_h'])}</div>
    <div class="preguntas">
{faq}
    </div>
  </section>

  <section class="banda oscura final" aria-labelledby="final-h">
    <div>{h2('final-h', t['final_h'])}<p>{t['final_p']}</p></div>
    <a class="boton boton-amarillo" href="{STORE}">{t['cta']}</a>
  </section>
</main>

<footer class="pie">
  <div class="lienzo">
    <p class="aviso">{t['foot']}</p>
    <a href="{t['guides_url']}">{t['nav_guides']}</a>
    <a href="{t['privacy']}">{t['foot_priv']}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <a href="{t['other']}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_name']}</a>
  </div>
</footer>
<script>
(function () {{
  var els = document.querySelectorAll('[data-aparece]');
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{
    els.forEach(function (e) {{ e.classList.add('visible'); }});
  }} else {{
    var io = new IntersectionObserver(function (entradas) {{
      entradas.forEach(function (e) {{
        if (e.isIntersecting) {{ e.target.classList.add('visible'); io.unobserve(e.target); }}
      }});
    }}, {{ threshold: 0.15, rootMargin: '0px 0px -40px 0px' }});
    els.forEach(function (e) {{ io.observe(e); }});
  }}
}})();
(function () {{
  // The menu marks the section on screen, and closes on mobile after choosing one
  var menu = document.querySelector('.menu');
  document.querySelectorAll('.menu-panel a').forEach(function (a) {{ a.addEventListener('click', function () {{ menu.open = false; }}); }});
  if (!('IntersectionObserver' in window)) return;
  var enlaces = document.querySelectorAll('[data-seccion]');
  var io = new IntersectionObserver(function (entradas) {{
    entradas.forEach(function (e) {{
      if (!e.isIntersecting) return;
      enlaces.forEach(function (a) {{
        if (a.dataset.seccion === e.target.id) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
      }});
    }});
  }}, {{ rootMargin: '-45% 0px -50% 0px' }});
  ['how', 'account', 'backup', 'teams', 'privacy', 'faq'].forEach(function (id) {{ var s = document.getElementById(id); if (s) io.observe(s); }});
}})();
(function () {{
  // The demo plays by itself while it is on screen, unless the visitor paused it or prefers less motion
  var v = document.querySelector('.video video');
  if (!v || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var solo = false, parado = false;
  v.addEventListener('pause', function () {{ if (!solo && !v.ended) parado = true; solo = false; }});
  v.addEventListener('play', function () {{ parado = false; }});
  new IntersectionObserver(function (e) {{
    if (e[0].isIntersecting) {{ if (!parado) {{ var p = v.play(); if (p) p.catch(function () {{}}); }} }}
    else if (!v.paused) {{ solo = true; v.pause(); }}
  }}, {{ threshold: 0.4 }}).observe(v);
}})();
(function () {{
  // "Moving several people at your company?" form (#teams). Sent to the Ferry inbox by /api/teams.
  var form = document.getElementById('equipo');
  if (!form) return;
  var estado = document.getElementById('eq-estado');
  var boton = form.querySelector('button');
  var de = new URLSearchParams(location.search).get('de') === 'welcome' ? 'welcome' : 'site';
  function aviso(texto) {{ estado.textContent = texto; estado.className = 'pro-nota mal'; }}
  form.addEventListener('submit', function (ev) {{
    ev.preventDefault();
    var tamano = form.querySelector('input[name=tamano]:checked');
    var email = form.email.value.trim();
    if (!tamano) {{ aviso(estado.dataset.need); return; }}
    if (!email || !form.email.checkValidity()) {{ aviso(estado.dataset.mail); form.email.focus(); return; }}
    boton.disabled = true;
    var datos = {{ tamano: tamano.value, email: email, texto: form.texto.value.trim(), origen: de, lang: document.documentElement.lang, website: form.website.value }};
    fetch('/api/teams', {{ method: 'POST', headers: {{ 'content-type': 'application/json' }}, body: JSON.stringify(datos) }})
      .then(function (r) {{ return r.json().then(function (d) {{ if (!r.ok || !d.ok) throw new Error('x'); }}); }})
      .then(function () {{
        form.hidden = true;
        var gracias = document.createElement('p');
        gracias.className = 'fb-gracias'; gracias.setAttribute('role', 'status'); gracias.tabIndex = -1;
        gracias.textContent = estado.dataset.ok;
        form.parentNode.appendChild(gracias);
        gracias.focus();
      }})
      .catch(function () {{ aviso(estado.dataset.err); boton.disabled = false; }});
  }});
}})();
{JS_BACKUP}
</script>
</body>
</html>
'''

# ---------- Guide pages (SEO) ----------
G = {
 'en': dict(
  lang='en', base='../../', home='../../', other='../../es/guias/mover-proyectos-de-claude-a-otra-cuenta/', other_lang='es', other_name='Español',
  canon='https://getferry.net/guides/move-claude-projects-to-another-account/',
  alt_en='https://getferry.net/guides/move-claude-projects-to-another-account/', alt_es='https://getferry.net/es/guias/mover-proyectos-de-claude-a-otra-cuenta/',
  title='How to move Claude projects to another account (2026 guide)',
  desc='Three ways to move Claude projects, chats and memory to another claude.ai account: Claude\'s built-in move, doing it by hand, or with the Ferry extension (free plan).',
  add='Add to Chrome', updated='Updated 17 November 2026',
  h1='How to move Claude projects to another account',
  lead='New job, a company Team plan, a second personal account, or leaving a school account behind. Here is what Claude lets you move, what it does not, and the fastest way to bring your projects, chats and memory along.',
  body="""
<h2>First, which move do you need?</h2>
<div class="tabla"><table>
<thead><tr><th>Your situation</th><th>Best option</th></tr></thead>
<tbody>
<tr><td>Personal account into your company's Team or Enterprise plan, <b>same email</b>, and you want to move everything</td><td>Claude's built-in move</td></tr>
<tr><td>Accounts with <b>different emails</b></td><td>Ferry, or by hand</td></tr>
<tr><td><b>Work account to personal</b> (for example, when you leave a job)</td><td>Ferry, or by hand</td></tr>
<tr><td>Between <b>two personal accounts</b></td><td>Ferry, or by hand</td></tr>
<tr><td>Only <b>some</b> projects or chats</td><td>Ferry, or by hand</td></tr>
</tbody></table></div>

<h2>Option 1: Claude's built-in move (same email only)</h2>
<p>If your personal account and your company's Team or Enterprise account use the same email address, Claude can move your personal account into the organization. You choose this when you join, or later from the organization account. Chats, projects with their instructions and files, and Claude's memory come along.</p>
<p>Know the limits before you start:</p>
<ul>
<li>It only works with the <b>same email</b>. Claude cannot move chats from one email address to another.</li>
<li>It moves <b>everything or nothing</b>. You cannot pick which chats or projects go.</li>
<li>It <b>cannot be undone</b>, and your personal account is closed afterwards.</li>
<li>Some things never move, such as custom skills, app connections and public share links.</li>
</ul>

<h2>Option 2: By hand</h2>
<p>For any other move, you can rebuild the project yourself. It works, but it takes a while with large projects.</p>
<ol>
<li>In the old account, open the project and copy its <b>instructions</b>.</li>
<li>Download every <b>knowledge file</b>, one by one.</li>
<li>Ask Claude, inside the project, to summarize what it remembers about it, and save that answer as a text file.</li>
<li>Copy any <b>chats</b> you want to keep into text files. There is no way to import a chat into another account.</li>
<li>In the new account, create a project, paste the instructions and upload the files from steps 2 to 4.</li>
</ol>
<p>Claude's data export (Settings, Privacy) does not help here: it is a download for your records and cannot be imported into another account.</p>

<h2>Option 3: With Ferry, in a few clicks</h2>
<p>Ferry is a Chrome extension that does option 2 for you, between any two claude.ai accounts. Its free plan covers 10 chats and 2 projects.</p>
<ol>
<li>Install Ferry and open claude.ai with the <b>old account</b>.</li>
<li>Open Ferry from the toolbar, choose <b>Take from this account</b>, pick the project and save it. You get one ZIP file with the instructions, files, project memory and chats.</li>
<li>Log in to claude.ai with the <b>new account</b>.</li>
<li>Open Ferry again, choose <b>Bring to this account</b> and select the ZIP. Pick which memory notes and chats to include, then click once.</li>
</ol>
<p>Ferry recreates it as a private project with the original instructions and files, plus a CONTEXT.md file with what Claude remembered. It can also take a single chat and continue it in the other account. Everything happens in your browser: Ferry has no servers.</p>

<h2>What about Claude's memory?</h2>
<p>Memory does not carry over between separate accounts, except with Claude's built-in move above. With Ferry, project memory arrives as a CONTEXT.md file inside the new project, so Claude can read it from the first chat. Your account memory can come along too, as an optional file.</p>
""",
  cta_h='Move your first project now', cta_p='Free plan, no sign-up, and it runs in your browser.', cta='Add to Chrome for free',
  foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy', privacy='../../privacy.html',
 ),
 'es': dict(
  lang='es', base='../../../', home='../../', other='../../../guides/move-claude-projects-to-another-account/', other_lang='en', other_name='English',
  canon='https://getferry.net/es/guias/mover-proyectos-de-claude-a-otra-cuenta/',
  alt_en='https://getferry.net/guides/move-claude-projects-to-another-account/', alt_es='https://getferry.net/es/guias/mover-proyectos-de-claude-a-otra-cuenta/',
  title='Cómo mover proyectos de Claude a otra cuenta (guía 2026)',
  desc='Tres formas de mover proyectos, chats y memoria de Claude a otra cuenta de claude.ai: la migración de Claude, a mano o con la extensión Ferry (plan gratis).',
  add='Añadir a Chrome', updated='Actualizada el 17 de noviembre de 2026',
  h1='Cómo mover proyectos de Claude a otra cuenta',
  lead='Un trabajo nuevo, el plan Team de tu empresa, una segunda cuenta personal o dejar atrás la cuenta de la universidad. Esto es lo que Claude te deja mover, lo que no, y la forma más rápida de llevarte tus proyectos, chats y memoria.',
  body="""
<h2>Primero, ¿qué cambio necesitas?</h2>
<div class="tabla"><table>
<thead><tr><th>Tu situación</th><th>Mejor opción</th></tr></thead>
<tbody>
<tr><td>Cuenta personal al plan Team o Enterprise de tu empresa, <b>mismo correo</b>, y quieres moverlo todo</td><td>La migración de Claude</td></tr>
<tr><td>Cuentas con <b>correos distintos</b></td><td>Ferry, o a mano</td></tr>
<tr><td><b>De la cuenta del trabajo a la personal</b> (por ejemplo, al dejar un trabajo)</td><td>Ferry, o a mano</td></tr>
<tr><td>Entre <b>dos cuentas personales</b></td><td>Ferry, o a mano</td></tr>
<tr><td>Solo <b>algunos</b> proyectos o chats</td><td>Ferry, o a mano</td></tr>
</tbody></table></div>

<h2>Opción 1: la migración de Claude (solo con el mismo correo)</h2>
<p>Si tu cuenta personal y la cuenta Team o Enterprise de tu empresa usan el mismo correo, Claude puede mover tu cuenta personal a la organización. Se elige al unirte, o más tarde desde la cuenta de la organización. Se mueven los chats, los proyectos con sus instrucciones y archivos, y la memoria de Claude.</p>
<p>Conoce los límites antes de empezar:</p>
<ul>
<li>Solo funciona con el <b>mismo correo</b>. Claude no puede mover chats de un correo a otro.</li>
<li>Mueve <b>todo o nada</b>. No puedes elegir qué chats o proyectos se llevan.</li>
<li><b>No se puede deshacer</b>, y tu cuenta personal se cierra después.</li>
<li>Algunas cosas nunca se mueven, como las skills personalizadas, las conexiones con apps y los enlaces públicos.</li>
</ul>

<h2>Opción 2: a mano</h2>
<p>Para cualquier otro caso, puedes rehacer el proyecto tú mismo. Funciona, pero lleva tiempo con proyectos grandes.</p>
<ol>
<li>En la cuenta antigua, abre el proyecto y copia sus <b>instrucciones</b>.</li>
<li>Descarga todos los <b>archivos de conocimiento</b>, uno a uno.</li>
<li>Pide a Claude, dentro del proyecto, que resuma lo que recuerda de él, y guarda esa respuesta en un archivo de texto.</li>
<li>Copia los <b>chats</b> que quieras conservar en archivos de texto. No hay forma de importar un chat en otra cuenta.</li>
<li>En la cuenta nueva, crea un proyecto, pega las instrucciones y sube los archivos de los pasos 2 a 4.</li>
</ol>
<p>La exportación de datos de Claude (Ajustes, Privacidad) no sirve para esto: es una descarga para tu archivo y no se puede importar en otra cuenta.</p>

<h2>Opción 3: con Ferry, en unos clics</h2>
<p>Ferry es una extensión de Chrome que hace la opción 2 por ti, entre dos cuentas de claude.ai cualesquiera. Su plan gratis llega a 10 chats y 2 proyectos.</p>
<ol>
<li>Instala Ferry y abre claude.ai con la <b>cuenta antigua</b>.</li>
<li>Abre Ferry desde la barra, elige <b>Llevar desde esta cuenta</b>, escoge el proyecto y guárdalo. Obtienes un único ZIP con las instrucciones, los archivos, la memoria del proyecto y los chats.</li>
<li>Entra en claude.ai con la <b>cuenta nueva</b>.</li>
<li>Abre Ferry otra vez, elige <b>Traer a esta cuenta</b> y selecciona el ZIP. Marca qué notas de memoria y qué chats incluir, y haz un clic.</li>
</ol>
<p>Ferry lo vuelve a crear como proyecto privado, con las instrucciones y archivos originales y un archivo CONTEXTO.md con lo que Claude recordaba. También puede llevarse un chat suelto y seguirlo en la otra cuenta. Todo ocurre en tu navegador: Ferry no tiene servidores.</p>

<h2>¿Y la memoria de Claude?</h2>
<p>La memoria no pasa entre cuentas separadas, salvo con la migración de Claude de arriba. Con Ferry, la memoria del proyecto llega como un archivo CONTEXTO.md dentro del proyecto nuevo, así Claude la puede leer desde el primer chat. La memoria de tu cuenta también puede venir, como archivo opcional.</p>
""",
  cta_h='Mueve tu primer proyecto ahora', cta_p='Plan gratis, sin registro y funciona en tu navegador.', cta='Añadir a Chrome gratis',
  foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad', privacy='../../../privacy.html#es',
 ),
}

G['en']['related'] = '<p>Want to move your chats too? Read <a href="../move-claude-chats-to-another-account/">How to move your Claude chats to another account</a>.</p>'
G['es']['related'] = '<p>¿Quieres mover también tus chats? Lee <a href="../mover-chats-de-claude-a-otra-cuenta/">Cómo mover tus chats de Claude a otra cuenta</a>.</p>'

# Second guide: chats (16 Dec 2026)
G2 = {
 'en': dict(
  lang='en', base='../../', home='../../', other='../../es/guias/mover-chats-de-claude-a-otra-cuenta/', other_lang='es', other_name='Español',
  canon='https://getferry.net/guides/move-claude-chats-to-another-account/',
  alt_en='https://getferry.net/guides/move-claude-chats-to-another-account/', alt_es='https://getferry.net/es/guias/mover-chats-de-claude-a-otra-cuenta/',
  date='2026-12-16',
  title='How to move Claude chats to another account (yes, you can) · 2026',
  desc="Claude can't import chats, but you can still move them: copy them by hand, keep Claude's export as a backup, or move your whole account with the Ferry extension (free plan).",
  add='Add to Chrome', updated='Updated 16 December 2026 · By Alex, who made Ferry',
  h1='How to move your Claude chats to another account',
  lead="Yes, you can. Claude can't import chats, and most guides stop there, but you can save every chat from your old account and keep using the ones you need in the new one, even with a different email. Free options first.",
  body="""
<h2>Why most guides say it can't be done</h2>
<p>Claude has no way to import chats. Its data export (Settings → Privacy → Export data) is a download for your records, and Anthropic says it can't be imported into another personal account. You can't change the email on a Claude account either.</p>
<p>The one built-in exception: if you join your company's Team or Enterprise plan with the <b>same email</b>, Claude can move your whole personal account into it. Everything or nothing, and it can't be undone. For any other case (a different email, two personal accounts, work to personal), Claude offers nothing.</p>
<p>But "no import" doesn't mean your chats are stuck. You can save them and keep working with them in the new account. Here are the options, free ones first.</p>

<h2>Which option fits you?</h2>
<div class="tabla"><table>
<thead><tr><th>Your situation</th><th>Best option</th></tr></thead>
<tbody>
<tr><td>A <b>few chats</b></td><td>Option 1, by hand</td></tr>
<tr><td>Only a <b>backup</b>, you won't use them in the new account</td><td>Option 2, Claude's export, or Ferry</td></tr>
<tr><td><b>Many chats</b>, projects or the <b>whole account</b></td><td>Option 3, Ferry</td></tr>
<tr><td><b>Same email</b>, into your company's Team or Enterprise plan, and you want everything</td><td>Claude's built-in move</td></tr>
</tbody></table></div>

<h2>Option 1: By hand (free, for a few chats)</h2>
<ol>
<li>Open the chat in the old account and copy the whole conversation (or each message with its copy button).</li>
<li>Paste it into a text file and save it.</li>
<li>In the new account, start a chat, attach the file and write something like "This is our previous conversation, let's continue from here".</li>
</ol>
<p>It works well for two or three chats. With dozens it takes hours, and it's easy to miss part of a long chat.</p>

<h2>Option 2: Claude's data export (free, backup only)</h2>
<p>In the old account, go to Settings → Privacy → Export data. Claude emails you a link to a ZIP with all your conversations in one JSON file. Download it soon, because the link expires. It's a good backup, but it's one huge JSON file that's hard to read, and you can't import it into the new account.</p>

<h2>Option 3: With Ferry (the whole account at once)</h2>
<p>Ferry is a Chrome extension I built for exactly this. It saves your whole account into one file and brings it into the new one, even if the emails are different. The free plan covers 10 chats and 2 projects; with Pro you can save as many as you like.</p>
<ol>
<li>Install Ferry and open claude.ai with the <b>old account</b>.</li>
<li>Open Ferry and choose <b>Take from this account</b> → <b>Whole account</b> → <b>Save the whole account</b>. You get one ZIP with every project, every chat and your memory.</li>
<li>Log in to claude.ai with the <b>new account</b>, open Ferry, choose <b>Bring to this account</b> and select the ZIP.</li>
<li>Pick the projects and the chats you want to keep working on, and click once.</li>
</ol>
<p>Everything happens in your browser: Ferry has no servers.</p>

<h2>What arrives in the new account, honestly</h2>
<div class="tabla"><table>
<thead><tr><th>What</th><th>In the new account</th></tr></thead>
<tbody>
<tr><td><b>Projects</b></td><td>Created again with their instructions and files</td></tr>
<tr><td><b>Chats you pick</b></td><td>Each one opens as a new chat with the old conversation attached and its original title, inside its project, so Claude reads it and you continue where you left off. Up to 30 per run, and each one uses one message.</td></tr>
<tr><td><b>All other chats</b></td><td>Saved in the ZIP as Markdown files you can read</td></tr>
<tr><td><b>Your account memory</b></td><td>Optional, as a file Claude can read</td></tr>
<tr><td><b>Images and PDFs</b> you uploaded inside chats</td><td>Not copied, only their names</td></tr>
</tbody></table></div>
<p>Old chats aren't rebuilt message by message: Claude doesn't let any tool do that. The new chat carries the whole old conversation, so in practice you pick up where you left off.</p>

<h2>I tried it on my own account</h2>
<p>On 6 December 2026 I saved my real Claude account with Ferry: 307 chats in about 4 to 5 minutes, in a 4.3 MB ZIP. Then I brought projects and a few chats into my other account. It worked: the projects were there, and each chat I picked continued with the old conversation attached.</p>

<h2>Questions</h2>
<h3>Can I move chats between two personal Claude accounts?</h3>
<p>Not with Claude itself. With Ferry, yes: it works between any two claude.ai accounts.</p>
<h3>Does it work if the new account has a different email?</h3>
<p>Yes. Ferry doesn't care about the email: you just log in to each account in turn.</p>
<h3>Do I need to keep the old account?</h3>
<p>Only until you've saved the ZIP. Keep that file somewhere safe: it's a full copy of your account.</p>
<h3>Is Ferry made by Anthropic?</h3>
<p>No. It's an independent tool I built. Claude is a trademark of Anthropic.</p>
""",
  related='<p>Moving just one project? Read <a href="../move-claude-projects-to-another-account/">How to move Claude projects to another account</a>.</p>',
  cta_h='Move your whole account now', cta_p='Free plan, no sign-up, and it runs in your browser.', cta="Add to Chrome for free",
  foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy', privacy='../../privacy.html',
 ),
 'es': dict(
  lang='es', base='../../../', home='../../', other='../../../guides/move-claude-chats-to-another-account/', other_lang='en', other_name='English',
  canon='https://getferry.net/es/guias/mover-chats-de-claude-a-otra-cuenta/',
  alt_en='https://getferry.net/guides/move-claude-chats-to-another-account/', alt_es='https://getferry.net/es/guias/mover-chats-de-claude-a-otra-cuenta/',
  date='2026-12-16',
  title='Cómo mover tus chats de Claude a otra cuenta (sí se puede) · 2026',
  desc='Claude no importa chats, pero puedes moverlos igual: copiarlos a mano, guardar la exportación de Claude como copia o mover toda tu cuenta con la extensión Ferry (plan gratis).',
  add='Añadir a Chrome', updated='Actualizada el 16 de diciembre de 2026 · Por Alex, el creador de Ferry',
  h1='Cómo mover tus chats de Claude a otra cuenta',
  lead='Sí se puede. Claude no importa chats, y casi todas las guías se quedan ahí, pero puedes guardar todos los chats de tu cuenta antigua y seguir usando los que necesites en la nueva, aunque tenga otro correo. Primero, las opciones gratis.',
  body="""
<h2>Por qué casi todas las guías dicen que no se puede</h2>
<p>Claude no tiene forma de importar chats. Su exportación de datos (Configuración → Privacidad → Exportar datos) es una descarga para que la guardes, y Anthropic dice que no se puede importar en otra cuenta personal. Tampoco se puede cambiar el correo de una cuenta de Claude.</p>
<p>La única excepción: si entras en el plan Team o Enterprise de tu empresa con el <b>mismo correo</b>, Claude puede pasar toda tu cuenta personal a la de la empresa. Todo o nada, y sin vuelta atrás. Para cualquier otro caso (otro correo, dos cuentas personales, del trabajo a personal), Claude no ofrece nada.</p>
<p>Pero que no se puedan importar no significa que tus chats se queden atrapados. Puedes guardarlos y seguir trabajando con ellos en la cuenta nueva. Estas son las opciones, primero las gratis.</p>

<h2>¿Qué opción te conviene?</h2>
<div class="tabla"><table>
<thead><tr><th>Tu caso</th><th>La mejor opción</th></tr></thead>
<tbody>
<tr><td>Unos <b>pocos chats</b></td><td>Opción 1, a mano</td></tr>
<tr><td>Solo una <b>copia de seguridad</b>, no los vas a usar en la cuenta nueva</td><td>Opción 2, la exportación de Claude, o Ferry</td></tr>
<tr><td><b>Muchos chats</b>, proyectos o <b>toda la cuenta</b></td><td>Opción 3, Ferry</td></tr>
<tr><td><b>Mismo correo</b>, al plan Team o Enterprise de tu empresa, y lo quieres todo</td><td>La migración de Claude</td></tr>
</tbody></table></div>

<h2>Opción 1: A mano (gratis, para pocos chats)</h2>
<ol>
<li>Abre el chat en la cuenta antigua y copia la conversación entera (o cada mensaje con su botón de copiar).</li>
<li>Pégala en un archivo de texto y guárdalo.</li>
<li>En la cuenta nueva, empieza un chat, adjunta el archivo y escribe algo como "Esta es nuestra conversación anterior, sigamos desde aquí".</li>
</ol>
<p>Funciona bien para dos o tres chats. Con decenas te lleva horas, y es fácil dejarte un trozo de un chat largo.</p>

<h2>Opción 2: La exportación de Claude (gratis, solo copia de seguridad)</h2>
<p>En la cuenta antigua, ve a Configuración → Privacidad → Exportar datos. Claude te manda por correo un enlace a un ZIP con todas tus conversaciones en un archivo JSON. Descárgalo pronto, porque el enlace caduca. Es una buena copia de seguridad, pero es un JSON enorme y difícil de leer, y no se puede importar en la cuenta nueva.</p>

<h2>Opción 3: Con Ferry (toda la cuenta de golpe)</h2>
<p>Ferry es una extensión de Chrome que hice justo para esto. Guarda toda tu cuenta en un archivo y la lleva a la nueva, aunque tengan correos distintos. El plan gratis llega a 10 chats y 2 proyectos; Pro no tiene límites.</p>
<ol>
<li>Instala Ferry y abre claude.ai con la <b>cuenta antigua</b>.</li>
<li>Abre Ferry y elige <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b> → <b>Guardar toda la cuenta</b>. Te queda un ZIP con todos los proyectos, todos los chats y tu memoria.</li>
<li>Entra en claude.ai con la <b>cuenta nueva</b>, abre Ferry, elige <b>Traer a esta cuenta</b> y selecciona el ZIP.</li>
<li>Elige los proyectos y los chats con los que quieres seguir trabajando, y haz clic una vez.</li>
</ol>
<p>Todo pasa en tu navegador: Ferry no tiene servidores.</p>

<h2>Qué llega a la cuenta nueva, sin adornos</h2>
<div class="tabla"><table>
<thead><tr><th>Qué</th><th>En la cuenta nueva</th></tr></thead>
<tbody>
<tr><td><b>Proyectos</b></td><td>Se crean de nuevo con sus instrucciones y archivos</td></tr>
<tr><td><b>Los chats que elijas</b></td><td>Cada uno se abre como un chat nuevo con la conversación antigua adjunta y su título original, dentro de su proyecto, para que Claude la lea y sigas donde lo dejaste. Hasta 30 cada vez, y cada uno gasta un mensaje.</td></tr>
<tr><td><b>El resto de chats</b></td><td>Guardados en el ZIP como archivos Markdown que puedes leer</td></tr>
<tr><td><b>La memoria de tu cuenta</b></td><td>Opcional, como un archivo que Claude puede leer</td></tr>
<tr><td><b>Imágenes y PDF</b> que subiste dentro de los chats</td><td>No se copian, solo su nombre</td></tr>
</tbody></table></div>
<p>Los chats antiguos no se recrean mensaje a mensaje: Claude no deja hacerlo a ninguna herramienta. El chat nuevo lleva la conversación antigua entera, así que en la práctica sigues donde lo dejaste.</p>

<h2>Lo he probado con mi propia cuenta</h2>
<p>El 6 de diciembre de 2026 guardé mi cuenta real de Claude con Ferry: 307 chats en unos 4 o 5 minutos, en un ZIP de 4,3 MB. Después traje proyectos y algunos chats a mi otra cuenta. Funcionó: los proyectos estaban ahí, y cada chat que elegí siguió con la conversación antigua adjunta.</p>

<h2>Preguntas</h2>
<h3>¿Puedo mover chats entre dos cuentas personales de Claude?</h3>
<p>Con Claude, no. Con Ferry, sí: funciona entre dos cuentas cualesquiera de claude.ai.</p>
<h3>¿Funciona si la cuenta nueva tiene otro correo?</h3>
<p>Sí. A Ferry le da igual el correo: solo tienes que entrar en cada cuenta por turnos.</p>
<h3>¿Tengo que conservar la cuenta antigua?</h3>
<p>Solo hasta que hayas guardado el ZIP. Guarda ese archivo en un sitio seguro: es una copia completa de tu cuenta.</p>
<h3>¿Ferry es de Anthropic?</h3>
<p>No. Es una herramienta independiente que he hecho yo. Claude es una marca de Anthropic.</p>
""",
  related='<p>¿Solo quieres mover un proyecto? Lee <a href="../mover-proyectos-de-claude-a-otra-cuenta/">Cómo mover proyectos de Claude a otra cuenta</a>.</p>',
  cta_h='Mueve toda tu cuenta ahora', cta_p='Plan gratis, sin registro y funciona en tu navegador.', cta='Añadir a Chrome gratis',
  foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad', privacy='../../../privacy.html#es',
 ),
}

# ---------- More guides (16 Dec 2026) ----------
def _mk(lang, en_slug, es_slug, **kw):
    if lang == 'en':
        d = dict(lang='en', base='../../', home='../../', other=f'../../es/guias/{es_slug}/', other_lang='es', other_name='Español',
                 canon=f'https://getferry.net/guides/{en_slug}/', add='Add to Chrome',
                 updated='Updated 16 December 2026 · By Alex, who made Ferry',
                 cta_p='Free plan, no sign-up, and it runs in your browser.', cta="Add to Chrome for free",
                 foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy', privacy='../../privacy.html')
    else:
        d = dict(lang='es', base='../../../', home='../../', other=f'../../../guides/{en_slug}/', other_lang='en', other_name='English',
                 canon=f'https://getferry.net/es/guias/{es_slug}/', add='Añadir a Chrome',
                 updated='Actualizada el 16 de diciembre de 2026 · Por Alex, el creador de Ferry',
                 cta_p='Plan gratis, sin registro y funciona en tu navegador.', cta='Añadir a Chrome gratis',
                 foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad', privacy='../../../privacy.html#es')
    d.update(alt_en=f'https://getferry.net/guides/{en_slug}/', alt_es=f'https://getferry.net/es/guias/{es_slug}/', date='2026-12-16')
    d.update(kw)
    return d

G3 = {}

# 1. Change Claude email
G3['change-claude-email'] = {
 'en': _mk('en', 'change-claude-email', 'cambiar-el-correo-de-claude',
  title='How to change your Claude email without losing your chats (2026)',
  desc="Claude doesn't let you change your account email. Here's the safe way to move to a new email: save your chats, projects and memory first, then bring them to the new account.",
  h1='How to change your Claude email (and keep your chats)',
  lead="You can't change the email on a Claude account. The only way is a new account with the new email, and the old account's chats don't come along by themselves. Here's how to switch without losing anything.",
  cta_h='Save your account before you switch',
  body="""
<h2>Short answer</h2>
<p>Claude's help center says it isn't possible to change the email on an account. What it tells you to do is cancel your paid plan, delete the old account and sign up again with the new email. If you follow that as written, every chat and project in the old account is gone. Save them first, and bring them to the new account afterwards.</p>

<h2>Why you can't just change it</h2>
<p>A Claude account is tied to one email address, and there's no setting to change it. Anthropic also says its data export can't be imported into another personal account, and that it doesn't support moving data between personal accounts. So the new account starts empty.</p>
<p>If you've lost access to the old email and can't log in, Claude's help center says to contact Support from an address you can reach and copy the old address in.</p>

<h2>The safe order, step by step</h2>
<ol>
<li><b>Save your old account.</b> Open claude.ai with the old account, open Ferry and choose <b>Take from this account</b> → <b>Whole account</b> → <b>Save the whole account</b>. You get one ZIP with every project, every chat and your memory. For an extra copy, also run Claude's export (Settings → Privacy → Export data) and download it the same day: the link expires after 24 hours.</li>
<li><b>Cancel your paid plan</b> in the old account, if you have one.</li>
<li><b>Free your phone number</b> if you want to verify the new account with it: Claude's help center says to ask Support to unlink it from the old account.</li>
<li><b>Create the new account</b> with the new email, and subscribe again if you need a paid plan.</li>
<li><b>Bring everything in.</b> In the new account, open Ferry, choose <b>Bring to this account</b> and select the ZIP. Pick the projects and the chats you want to keep working on.</li>
<li><b>Check, then delete.</b> Make sure what you need is there. Only then delete the old account, if you want to. Keep the ZIP somewhere safe: it's a full copy.</li>
</ol>

<h2>What arrives in the new account</h2>
<p>Projects are created again with their instructions and files. Each chat you pick opens as a new chat with the old conversation attached and its original title, so Claude reads it and you carry on (up to 30 per run, one message each). The rest of your chats stay in the ZIP as Markdown files. Images and PDFs you uploaded inside chats aren't copied, only their names. More detail in <a href="../move-claude-chats-to-another-account/">how to move your Claude chats to another account</a>.</p>

<h2>Questions</h2>
<h3>Can Claude Support move my chats to the new email?</h3>
<p>No. Anthropic says it doesn't support migrating data between personal accounts.</p>
<h3>My new email is my work email. Is there another way?</h3>
<p>If your company has a Team or Enterprise plan on that email, Claude can move a personal account into the organization, but only when both use the same email. With different emails, Ferry is the way.</p>
<h3>Do I lose my Pro plan?</h3>
<p>The plan belongs to the account: you cancel it in the old one and subscribe again in the new one.</p>
"""),
 'es': _mk('es', 'change-claude-email', 'cambiar-el-correo-de-claude',
  title='Cómo cambiar el correo de Claude sin perder tus chats (2026)',
  desc='Claude no deja cambiar el correo de una cuenta. Así se pasa a un correo nuevo sin perder nada: guarda antes tus chats, proyectos y memoria y llévalos a la cuenta nueva.',
  h1='Cómo cambiar el correo de Claude (y no perder tus chats)',
  lead='No se puede cambiar el correo de una cuenta de Claude. La única forma es una cuenta nueva con el correo nuevo, y los chats de la antigua no pasan solos. Así puedes cambiar sin perder nada.',
  cta_h='Guarda tu cuenta antes de cambiar',
  body="""
<h2>Respuesta corta</h2>
<p>La ayuda de Claude dice que no se puede cambiar el correo de una cuenta. Lo que te indica es cancelar tu plan de pago, borrar la cuenta antigua y registrarte de nuevo con el correo nuevo. Si lo haces tal cual, pierdes todos los chats y proyectos de la cuenta antigua. Guárdalos antes y llévalos después a la cuenta nueva.</p>

<h2>Por qué no se puede cambiar sin más</h2>
<p>Cada cuenta de Claude va unida a un correo y no hay ninguna opción para cambiarlo. Además, Anthropic dice que su exportación de datos no se puede importar en otra cuenta personal y que no permite mover datos entre cuentas personales. Así que la cuenta nueva empieza vacía.</p>
<p>Si ya no puedes entrar en el correo antiguo, la ayuda de Claude dice que escribas a Soporte desde un correo al que sí tengas acceso y pongas el antiguo en copia.</p>

<h2>El orden seguro, paso a paso</h2>
<ol>
<li><b>Guarda tu cuenta antigua.</b> Abre claude.ai con la cuenta antigua, abre Ferry y elige <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b> → <b>Guardar toda la cuenta</b>. Te queda un ZIP con todos los proyectos, todos los chats y tu memoria. Si quieres una copia extra, haz también la exportación de Claude (Configuración → Privacidad → Exportar datos) y descárgala el mismo día: el enlace caduca a las 24 horas.</li>
<li><b>Cancela tu plan de pago</b> en la cuenta antigua, si tienes uno.</li>
<li><b>Libera tu número de teléfono</b> si quieres verificar con él la cuenta nueva: la ayuda de Claude dice que pidas a Soporte que lo desvincule de la cuenta antigua.</li>
<li><b>Crea la cuenta nueva</b> con el correo nuevo y vuelve a suscribirte si necesitas un plan de pago.</li>
<li><b>Trae todo.</b> En la cuenta nueva, abre Ferry, elige <b>Traer a esta cuenta</b> y selecciona el ZIP. Elige los proyectos y los chats con los que quieres seguir trabajando.</li>
<li><b>Comprueba y luego borra.</b> Mira que tienes lo que necesitas. Solo entonces borra la cuenta antigua, si quieres. Guarda el ZIP en un sitio seguro: es una copia completa.</li>
</ol>

<h2>Qué llega a la cuenta nueva</h2>
<p>Los proyectos se crean de nuevo con sus instrucciones y archivos. Cada chat que elijas se abre como un chat nuevo con la conversación antigua adjunta y su título original, para que Claude la lea y sigas (hasta 30 cada vez, un mensaje cada uno). El resto de chats se quedan en el ZIP como archivos Markdown. Las imágenes y los PDF que subiste dentro de los chats no se copian, solo su nombre. Más detalles en <a href="../mover-chats-de-claude-a-otra-cuenta/">cómo mover tus chats de Claude a otra cuenta</a>.</p>

<h2>Preguntas</h2>
<h3>¿Soporte de Claude puede pasar mis chats al correo nuevo?</h3>
<p>No. Anthropic dice que no permite mover datos entre cuentas personales.</p>
<h3>Mi correo nuevo es el del trabajo. ¿Hay otra forma?</h3>
<p>Si tu empresa tiene un plan Team o Enterprise con ese correo, Claude puede pasar una cuenta personal a la organización, pero solo si las dos usan el mismo correo. Con correos distintos, la forma es Ferry.</p>
<h3>¿Pierdo mi plan Pro?</h3>
<p>El plan va con la cuenta: lo cancelas en la antigua y te suscribes de nuevo en la nueva.</p>
"""),
}

# 2. Leaving a company
G3['save-claude-chats-before-leaving-company'] = {
 'en': _mk('en', 'save-claude-chats-before-leaving-company', 'guardar-chats-de-claude-antes-de-dejar-la-empresa',
  title='Leaving your job? Save your Claude chats and projects first (2026)',
  desc="When you're removed from your company's Claude Team or Enterprise plan, your chats and private projects stay behind. Here's what happens and how to save what you're allowed to keep.",
  h1='Leaving your company: how to save your Claude chats and projects',
  lead="Your last day is coming and months of work live in the company's Claude account. Once you're removed you can't get back in, so do this before you go.",
  cta_h='Save your work before your last day',
  body="""
<h2>What happens when you're removed</h2>
<p>According to Claude's help center, removing someone from a Team or Enterprise organization doesn't delete their account or data, but the rest of the team can no longer open their chats, including chats they had shared. Private projects become unreachable for everyone else. Projects shared with the whole organization stay, under the Team tab.</p>
<p>In practice you lose access too: once you're out of the organization, you can't log in to it to save anything.</p>

<h2>First: decide what you can take</h2>
<p>Work chats often hold company information. Check your company's policy before you copy anything to a personal account, keep what's yours (notes, personal prompts, what you learned) and hand the work over:</p>
<ul>
<li><b>Projects your team needs:</b> Claude's help center says to change a private project's permissions so everyone in the organization can edit it, or to invite specific people with "Can edit".</li>
<li><b>Chats your team needs:</b> move the useful parts into a shared project before you go, because shared chat links stop working.</li>
</ul>

<h2>Option 1: Claude's own export (usually not available to you)</h2>
<p>On a Team or Enterprise plan, members can only export their own chats if an owner has turned that on. Otherwise only the Primary Owner can export the organization's data, so ask them if you need an official copy. Either way, the export is a JSON file for your records: it can't be imported into another account.</p>

<h2>Option 2: Save it with Ferry before your last day</h2>
<ol>
<li>Open claude.ai with your <b>work account</b> and open Ferry.</li>
<li>To save everything: <b>Take from this account</b> → <b>Whole account</b> → <b>Save the whole account</b>. To save only some things, use the <b>Projects</b> or <b>Chats</b> tab and save them one by one.</li>
<li>Keep the file. Later, log in to your <b>personal account</b>, open Ferry, choose <b>Bring to this account</b> and select it.</li>
</ol>
<p>Ferry only saves projects you created yourself, never the ones other people shared with the organization. Everything happens in your browser: Ferry has no servers.</p>

<h2>Checklist for your last week</h2>
<ul>
<li>Check what your company lets you keep.</li>
<li>Share the projects your team needs, with edit access.</li>
<li>Save what you're keeping, and open the file to check it's all there.</li>
<li>Have a personal Claude account ready to bring it into.</li>
</ul>

<h2>Questions</h2>
<h3>Does this work for university accounts?</h3>
<p>Yes. If your school's Claude account is closing or your school email is changing, save it the same way and bring it to a personal account.</p>
<h3>What if my company cancels the Team plan?</h3>
<p>Same idea: save what you can keep before it's cancelled. More in <a href="../claude-team-to-pro/">how to move from Claude Team to a personal Pro account</a>.</p>
"""),
 'es': _mk('es', 'save-claude-chats-before-leaving-company', 'guardar-chats-de-claude-antes-de-dejar-la-empresa',
  title='¿Dejas la empresa? Guarda antes tus chats y proyectos de Claude (2026)',
  desc='Cuando te sacan del plan Team o Enterprise de tu empresa, tus chats y proyectos privados se quedan atrás. Qué pasa exactamente y cómo guardar lo que puedes llevarte.',
  h1='Dejas la empresa: cómo guardar tus chats y proyectos de Claude',
  lead='Se acerca tu último día y tienes meses de trabajo en la cuenta de Claude de la empresa. Cuando te saquen ya no podrás entrar, así que hazlo antes de irte.',
  cta_h='Guarda tu trabajo antes de tu último día',
  body="""
<h2>Qué pasa cuando te sacan de la organización</h2>
<p>Según la ayuda de Claude, sacar a alguien de una organización Team o Enterprise no borra su cuenta ni sus datos, pero el resto del equipo ya no puede abrir sus chats, ni siquiera los que había compartido. Sus proyectos privados quedan fuera del alcance de los demás. Los proyectos compartidos con toda la organización se quedan, en la pestaña Team.</p>
<p>En la práctica, tú también pierdes el acceso: una vez fuera de la organización, no puedes entrar a guardar nada.</p>

<h2>Primero: decide qué puedes llevarte</h2>
<p>Los chats del trabajo suelen tener información de la empresa. Mira la política de tu empresa antes de copiar nada a una cuenta personal, quédate con lo tuyo (notas, prompts personales, lo que has aprendido) y deja el trabajo a tu equipo:</p>
<ul>
<li><b>Proyectos que necesita tu equipo:</b> la ayuda de Claude dice que cambies los permisos del proyecto privado para que toda la organización pueda editarlo, o que invites a personas concretas con permiso de edición.</li>
<li><b>Chats que necesita tu equipo:</b> pasa lo útil a un proyecto compartido antes de irte, porque los enlaces de chats compartidos dejan de funcionar.</li>
</ul>

<h2>Opción 1: La exportación de Claude (normalmente no la tienes)</h2>
<p>En un plan Team o Enterprise, los miembros solo pueden exportar sus propios chats si un propietario lo ha activado. Si no, solo el Propietario Principal puede exportar los datos de la organización, así que pídeselo si necesitas una copia oficial. En cualquier caso, la exportación es un JSON para guardar: no se puede importar en otra cuenta.</p>

<h2>Opción 2: Guárdalo con Ferry antes de tu último día</h2>
<ol>
<li>Abre claude.ai con tu <b>cuenta del trabajo</b> y abre Ferry.</li>
<li>Para guardarlo todo: <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b> → <b>Guardar toda la cuenta</b>. Para guardar solo algunas cosas, usa las pestañas <b>Proyectos</b> o <b>Chats</b> y guárdalas una a una.</li>
<li>Guarda el archivo. Más adelante, entra en tu <b>cuenta personal</b>, abre Ferry, elige <b>Traer a esta cuenta</b> y selecciónalo.</li>
</ol>
<p>Ferry solo guarda los proyectos que has creado tú, nunca los que otras personas han compartido con la organización. Todo pasa en tu navegador: Ferry no tiene servidores.</p>

<h2>Lista para tu última semana</h2>
<ul>
<li>Mira qué te deja llevarte tu empresa.</li>
<li>Comparte con permiso de edición los proyectos que necesita tu equipo.</li>
<li>Guarda lo que te llevas y abre el archivo para comprobar que está todo.</li>
<li>Ten lista una cuenta personal de Claude a la que traerlo.</li>
</ul>

<h2>Preguntas</h2>
<h3>¿Sirve para cuentas de la universidad?</h3>
<p>Sí. Si la cuenta de Claude de tu universidad se cierra o cambia tu correo de la universidad, guárdala igual y llévala a una cuenta personal.</p>
<h3>¿Y si mi empresa cancela el plan Team?</h3>
<p>Es lo mismo: guarda lo que puedas llevarte antes de que se cancele. Lo explico en <a href="../pasar-de-claude-team-a-pro/">cómo pasar de Claude Team a una cuenta Pro personal</a>.</p>
"""),
}

# 3. Team to Pro
G3['claude-team-to-pro'] = {
 'en': _mk('en', 'claude-team-to-pro', 'pasar-de-claude-team-a-pro',
  title='Moving from Claude Team to Pro: what happens to your chats (2026)',
  desc='Claude moves personal accounts into Team, but never back. Here is how to go from a Claude Team account to a personal Pro account and bring your chats and projects with you.',
  h1='How to move from Claude Team to a personal Pro account',
  lead='Your company stopped paying for Team, you went freelance, or your small team is cancelling the plan. Claude only moves accounts one way: into a team. Here is how to go the other way.',
  cta_h='Bring your work to your Pro account',
  body="""
<h2>Short answer</h2>
<p>There's no built-in move from Team to Pro. Claude's help center says that once content has been moved into an organization, it can't be moved back to a personal account. Your Team account and a personal account are separate accounts, even on the same email, so a Pro account starts empty unless you bring your work over yourself.</p>

<h2>Step 1: Save what you need from the Team account</h2>
<p>Do it while you still have access, and check your company's policy for anything that belongs to it.</p>
<ul>
<li><b>With Ferry:</b> open claude.ai with the Team account, open Ferry and choose <b>Take from this account</b> → <b>Whole account</b> → <b>Save the whole account</b>, or save single projects and chats from the <b>Projects</b> and <b>Chats</b> tabs.</li>
<li><b>With Claude's export:</b> members can only export their own data if an owner allows it, and the Primary Owner can export the whole organization from Organization settings → Data and privacy. It's a backup, not something you can import.</li>
</ul>

<h2>Step 2: Get your personal Pro account</h2>
<p>If you already have a personal account on the same email, switch to it by clicking your initials or name in the lower left corner of Claude. If not, sign up with an email you'll keep for a long time (it can't be changed later) and choose Pro.</p>

<h2>Step 3: Bring your work in</h2>
<p>In the personal account, open Ferry, choose <b>Bring to this account</b> and select the ZIP. Projects are created again with their instructions and files, and each chat you pick opens as a new chat with the old conversation attached (up to 30 per run, one message each). The rest of your chats stay in the ZIP.</p>

<h2>If you're the one cancelling the Team plan</h2>
<p>Tell your team before you cancel, so each person can save their own work. If you need a record, run an organization export from Organization settings → Data and privacy.</p>

<h2>Questions</h2>
<h3>Does my memory come with me?</h3>
<p>Not by itself. With Ferry, your account memory can come along as an optional file that Claude reads in the new account.</p>
<h3>Can I keep the same email?</h3>
<p>Yes. A Team account and a personal account can share one email, and you switch between them from the lower left corner.</p>
"""),
 'es': _mk('es', 'claude-team-to-pro', 'pasar-de-claude-team-a-pro',
  title='Pasar de Claude Team a Pro: qué pasa con tus chats (2026)',
  desc='Claude pasa cuentas personales a Team, pero nunca al revés. Cómo pasar de una cuenta de Claude Team a una cuenta Pro personal llevándote tus chats y proyectos.',
  h1='Cómo pasar de Claude Team a una cuenta Pro personal',
  lead='Tu empresa deja de pagar Team, te haces autónomo o tu equipo pequeño cancela el plan. Claude solo mueve cuentas en un sentido: hacia un equipo. Así se hace al revés.',
  cta_h='Lleva tu trabajo a tu cuenta Pro',
  body="""
<h2>Respuesta corta</h2>
<p>No hay una forma integrada de pasar de Team a Pro. La ayuda de Claude dice que, una vez que el contenido se ha movido a una organización, no se puede devolver a una cuenta personal. Tu cuenta de Team y una cuenta personal son cuentas distintas, aunque usen el mismo correo, así que una cuenta Pro empieza vacía si no te llevas tú el trabajo.</p>

<h2>Paso 1: Guarda lo que necesites de la cuenta de Team</h2>
<p>Hazlo mientras todavía tienes acceso, y mira la política de tu empresa para lo que sea suyo.</p>
<ul>
<li><b>Con Ferry:</b> abre claude.ai con la cuenta de Team, abre Ferry y elige <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b> → <b>Guardar toda la cuenta</b>, o guarda proyectos y chats sueltos desde las pestañas <b>Proyectos</b> y <b>Chats</b>.</li>
<li><b>Con la exportación de Claude:</b> los miembros solo pueden exportar sus datos si un propietario lo permite, y el Propietario Principal puede exportar toda la organización desde Configuración de la organización → Datos y privacidad. Es una copia de seguridad, no algo que puedas importar.</li>
</ul>

<h2>Paso 2: Consigue tu cuenta Pro personal</h2>
<p>Si ya tienes una cuenta personal con el mismo correo, cambia a ella haciendo clic en tus iniciales o tu nombre, abajo a la izquierda en Claude. Si no, regístrate con un correo que vayas a conservar mucho tiempo (luego no se puede cambiar) y elige Pro.</p>

<h2>Paso 3: Trae tu trabajo</h2>
<p>En la cuenta personal, abre Ferry, elige <b>Traer a esta cuenta</b> y selecciona el ZIP. Los proyectos se crean de nuevo con sus instrucciones y archivos, y cada chat que elijas se abre como un chat nuevo con la conversación antigua adjunta (hasta 30 cada vez, un mensaje cada uno). El resto de chats se quedan en el ZIP.</p>

<h2>Si eres quien cancela el plan Team</h2>
<p>Avisa a tu equipo antes de cancelar para que cada persona guarde su trabajo. Si necesitas un registro, haz una exportación de la organización desde Configuración de la organización → Datos y privacidad.</p>

<h2>Preguntas</h2>
<h3>¿Se viene mi memoria?</h3>
<p>Sola, no. Con Ferry, la memoria de tu cuenta puede venir como un archivo opcional que Claude lee en la cuenta nueva.</p>
<h3>¿Puedo seguir con el mismo correo?</h3>
<p>Sí. Una cuenta de Team y una personal pueden compartir correo, y cambias de una a otra desde la esquina inferior izquierda.</p>
"""),
}

# 4. Export one chat
G3['export-claude-chat'] = {
 'en': _mk('en', 'export-claude-chat', 'exportar-un-chat-de-claude',
  title='How to export a Claude chat to a file (2026)',
  desc="Claude has no button to export one chat. Three ways to do it: copy it, use Claude's full data export, or save any chat as a Markdown file in seconds with the Ferry extension (free plan).",
  h1='How to export a single Claude chat',
  lead="You want one conversation as a file: to keep it, share it or continue it somewhere else. Claude doesn't have a button for that. Here are the options.",
  cta_h='Save your first chat now',
  body="""
<h2>Short answer</h2>
<p>Claude's only export is for your whole account: one JSON file that arrives by email. For a single chat, copy it by hand or save it as a Markdown file with Ferry, which takes a few seconds.</p>

<h2>Option 1: Copy it by hand (free)</h2>
<p>Each message has a copy button. Copy your messages and Claude's answers one by one and paste them into a document. Fine for a short chat, slow for a long one, and it's easy to miss a message.</p>

<h2>Option 2: Claude's data export (free, whole account)</h2>
<p>Go to Settings → Privacy → Export data, on the web or in Claude Desktop (not in the mobile apps). Claude emails you a download link; you need to be signed in, and the link expires after 24 hours. You get every conversation in one JSON file, without the original files you uploaded. On a Team or Enterprise plan, members can only do this if an owner allows it.</p>
<p>It's a complete backup, but finding one chat inside a large JSON file isn't easy.</p>

<h2>Option 3: Save one chat as Markdown with Ferry (free plan)</h2>
<ol>
<li>Install Ferry and open claude.ai.</li>
<li>Open Ferry and choose <b>Take from this account</b> → <b>Chats</b>.</li>
<li>Search for the chat, pick it and click <b>Save</b>.</li>
</ol>
<p>You get an .md file in your Downloads with the whole conversation. Markdown opens in any text editor and in note apps like Obsidian or Notion. Images and PDFs you uploaded inside the chat aren't included, only their names.</p>

<h2>Bonus: continue the chat in another account</h2>
<p>That same .md file can go into another Claude account: open Ferry there, choose <b>Bring to this account</b> and select the file. A new chat opens with the conversation attached, and Claude tells you where you left off. It uses one message.</p>

<h2>Questions</h2>
<h3>Can I export a chat from the Claude mobile app?</h3>
<p>Claude's data export can't be run from the iOS or Android apps, and Ferry is a Chrome extension, so use a computer.</p>
<h3>Can I export a whole project?</h3>
<p>Yes: in Ferry, use the <b>Projects</b> tab. You get a ZIP with that project's instructions, files and chats. See <a href="../move-claude-projects-to-another-account/">how to move Claude projects to another account</a>.</p>
"""),
 'es': _mk('es', 'export-claude-chat', 'exportar-un-chat-de-claude',
  title='Cómo exportar un chat de Claude a un archivo (2026)',
  desc='Claude no tiene un botón para exportar un solo chat. Tres formas: copiarlo, usar la exportación completa de Claude o guardar cualquier chat en Markdown en segundos con la extensión Ferry (plan gratis).',
  h1='Cómo exportar un solo chat de Claude',
  lead='Quieres una conversación en un archivo: para guardarla, compartirla o seguirla en otro sitio. Claude no tiene un botón para eso. Estas son las opciones.',
  cta_h='Guarda tu primer chat ahora',
  body="""
<h2>Respuesta corta</h2>
<p>La única exportación de Claude es de toda la cuenta: un archivo JSON que te llega por correo. Para un solo chat, cópialo a mano o guárdalo como archivo Markdown con Ferry, que tarda unos segundos.</p>

<h2>Opción 1: Copiarlo a mano (gratis)</h2>
<p>Cada mensaje tiene un botón de copiar. Copia tus mensajes y las respuestas de Claude uno a uno y pégalos en un documento. Vale para un chat corto, pero en uno largo es lento y es fácil saltarse un mensaje.</p>

<h2>Opción 2: La exportación de Claude (gratis, toda la cuenta)</h2>
<p>Ve a Configuración → Privacidad → Exportar datos, en la web o en Claude Desktop (no en las apps del móvil). Claude te manda por correo un enlace de descarga: tienes que tener la sesión iniciada y el enlace caduca a las 24 horas. Recibes todas las conversaciones en un archivo JSON, sin los archivos originales que subiste. En un plan Team o Enterprise, los miembros solo pueden hacerlo si un propietario lo permite.</p>
<p>Es una copia completa, pero encontrar un chat dentro de un JSON grande no es fácil.</p>

<h2>Opción 3: Guardar un chat en Markdown con Ferry (plan gratis)</h2>
<ol>
<li>Instala Ferry y abre claude.ai.</li>
<li>Abre Ferry y elige <b>Llevar desde esta cuenta</b> → <b>Chats</b>.</li>
<li>Busca el chat, elígelo y pulsa <b>Guardar</b>.</li>
</ol>
<p>Te queda un archivo .md en Descargas con la conversación entera. Markdown se abre con cualquier editor de texto y en apps de notas como Obsidian o Notion. Las imágenes y los PDF que subiste dentro del chat no se incluyen, solo su nombre.</p>

<h2>Extra: sigue el chat en otra cuenta</h2>
<p>Ese mismo archivo .md se puede llevar a otra cuenta de Claude: abre Ferry en ella, elige <b>Traer a esta cuenta</b> y selecciona el archivo. Se abre un chat nuevo con la conversación adjunta, y Claude te dice en qué punto estabais. Gasta un mensaje.</p>

<h2>Preguntas</h2>
<h3>¿Puedo exportar un chat desde la app del móvil?</h3>
<p>La exportación de Claude no se puede hacer desde las apps de iOS o Android, y Ferry es una extensión de Chrome, así que usa un ordenador.</p>
<h3>¿Puedo exportar un proyecto entero?</h3>
<p>Sí: en Ferry, usa la pestaña <b>Proyectos</b>. Te queda un ZIP con las instrucciones, los archivos y los chats de ese proyecto. Mira <a href="../mover-proyectos-de-claude-a-otra-cuenta/">cómo mover proyectos de Claude a otra cuenta</a>.</p>
"""),
}


# 5. Migrate a Claude account (19 Dec 2026). Targets "migrate / transfer Claude account".
# Facts from Claude's help center (checked 19 Dec 2026): migration only into a Team or Enterprise organization with the
# same email, can't be undone, the personal account closes; exports can't be imported into another personal account.
G3['migrate-claude-account'] = {
 'en': _mk('en', 'migrate-claude-account', 'migrar-cuenta-de-claude',
  updated='Updated 19 December 2026 · By Alex, who made Ferry', date='2026-12-19',
  title='How to migrate your Claude account to another account (2026)',
  desc="Claude only migrates a personal account into a Team or Enterprise plan with the same email. Here's how to migrate or transfer your Claude account in every other case: chats, projects and memory.",
  h1='How to migrate your Claude account (even to a different email)',
  lead='New job, new email, leaving a company, or just a second account: you want your chats, projects and memory in the new one. Claude only does this in one case. Here is how to do it in all the others.',
  cta_h='Migrate your account with Ferry',
  body="""
<h2>Short answer</h2>
<p>Claude has one official migration: a personal account (Free, Pro or Max) moving into a company's Team or Enterprise organization, and only when both use the same email. It can't be undone, and the personal account closes afterwards. For any other move, Claude offers nothing: Anthropic says its data export can't be imported into another personal account and that it doesn't support migrating data between personal accounts. In those cases you save the old account with Ferry and bring it into the new one.</p>

<h2>Which case are you?</h2>
<div class="tabla"><table>
<thead><tr><th>Your move</th><th>Claude's migration</th><th>With Ferry</th></tr></thead>
<tbody>
<tr><td>Personal account into your company's Team or Enterprise, <b>same email</b></td><td>Yes</td><td>Not needed, but save a copy first</td></tr>
<tr><td>Personal account into your company's plan, <b>different email</b></td><td>No</td><td>Yes</td></tr>
<tr><td>One personal account to another (new email)</td><td>No</td><td>Yes</td></tr>
<tr><td>Work account to a personal one (leaving a company)</td><td>No</td><td>Yes, if your company allows it</td></tr>
<tr><td>Claude Team to a personal Pro account</td><td>No</td><td>Yes</td></tr>
</tbody></table></div>

<h2>Option 1: Claude's own migration (same email, into a company plan)</h2>
<p>If your company has a Team or Enterprise plan and your personal account uses your work email, Claude can move it into the organization. You start it from the web or Claude Desktop, not from the mobile apps. According to Claude's help center:</p>
<ul>
<li><b>What moves:</b> most chats, projects with their instructions and files, most uploaded files, and Claude's memory (unless your organization has memory turned off).</li>
<li><b>What doesn't:</b> custom skills, app connections, files over 11 MB inside projects, chats that are too large, and public links to chats and artifacts, among other things.</li>
<li><b>No way back:</b> once you click "Move now" it can't be reversed. Your personal account closes, and anything that didn't move is deleted.</li>
<li><b>Your company can see it:</b> the organization can access what you move.</li>
</ul>
<p>Because whatever doesn't move is deleted, save a full copy first: Ferry → <b>Take from this account</b> → <b>Whole account</b> → <b>Save the whole account</b>.</p>

<h2>Option 2: Migrate to any account with Ferry</h2>
<ol>
<li><b>Save the old account.</b> Open claude.ai with the old account, open Ferry and choose <b>Take from this account</b> → <b>Whole account</b> → <b>Save the whole account</b>. You get one ZIP: a folder for each of your projects (instructions, files, memory and chats), every other chat as a Markdown file, and your memory.</li>
<li><b>Log in to the new account.</b> It can use any email.</li>
<li><b>Bring it in.</b> Open Ferry, choose <b>Bring to this account</b> and select the ZIP. Tick the projects you want and the chats you want to keep working on.</li>
<li><b>Check, then decide.</b> Your old account isn't touched. Close it only when you're happy, and keep the ZIP somewhere safe as a backup.</li>
</ol>
<p>A real run: on 6 December 2026 I saved my own account, with 307 chats, in about 4 to 5 minutes, and the ZIP weighed 4.3 MB. Ferry reads chats one at a time so it doesn't overload claude.ai.</p>

<h2>What arrives in the new account</h2>
<ul>
<li><b>Projects</b> are created again with their instructions and files.</li>
<li><b>Chats you pick</b> open as new chats with the old conversation attached and their original title, so Claude reads them and you carry on where you left off. Up to 30 per run, and each one uses one message.</li>
<li><b>The rest of your chats</b> stay in the ZIP as Markdown files you can open, search or bring in later.</li>
<li><b>Your memory</b> can come along as a file Claude reads in each project, if you tick it.</li>
</ul>
<p>Claude doesn't let any tool recreate old chats exactly as they were, so they arrive as new chats that carry the old conversation. Images and PDFs you uploaded inside chats aren't copied, only their names.</p>

<h2>Questions</h2>
<h3>Can Claude Support migrate my account for me?</h3>
<p>Not between personal accounts: Anthropic says it doesn't support it.</p>
<h3>What happens to my Pro subscription?</h3>
<p>The plan belongs to the account. With Claude's migration into a company plan, Claude's help center says direct purchases are cancelled with a prorated refund (App Store subscriptions you cancel yourself). With Ferry, cancel the plan in the old account and subscribe again in the new one if you need it.</p>
<h3>Does my data go through Ferry's servers?</h3>
<p>No. Ferry runs in your browser and saves the ZIP straight to your computer.</p>
<h3>Can I migrate from my phone?</h3>
<p>No. Ferry is a Chrome extension, so use a computer. Claude's own migration can't be started from the mobile apps either.</p>
"""),
 'es': _mk('es', 'migrate-claude-account', 'migrar-cuenta-de-claude',
  updated='Actualizada el 19 de diciembre de 2026 · Por Alex, el creador de Ferry', date='2026-12-19',
  title='Cómo migrar tu cuenta de Claude a otra cuenta (2026)',
  desc='Claude solo migra una cuenta personal a un plan Team o Enterprise con el mismo correo. Así puedes migrar o transferir tu cuenta de Claude en todos los demás casos: chats, proyectos y memoria.',
  h1='Cómo migrar tu cuenta de Claude (aunque tenga otro correo)',
  lead='Trabajo nuevo, correo nuevo, dejas una empresa o simplemente tienes una segunda cuenta: quieres tus chats, proyectos y memoria en la nueva. Claude solo lo hace en un caso. Así se hace en todos los demás.',
  cta_h='Migra tu cuenta con Ferry',
  body="""
<h2>Respuesta corta</h2>
<p>Claude tiene una sola migración oficial: pasar una cuenta personal (Free, Pro o Max) a la organización Team o Enterprise de una empresa, y solo si las dos usan el mismo correo. No se puede deshacer y la cuenta personal se cierra después. Para cualquier otro cambio, Claude no ofrece nada: Anthropic dice que su exportación de datos no se puede importar en otra cuenta personal y que no permite migrar datos entre cuentas personales. En esos casos guardas la cuenta antigua con Ferry y la traes a la nueva.</p>

<h2>¿Cuál es tu caso?</h2>
<div class="tabla"><table>
<thead><tr><th>Tu cambio</th><th>Migración de Claude</th><th>Con Ferry</th></tr></thead>
<tbody>
<tr><td>Cuenta personal al Team o Enterprise de tu empresa, <b>mismo correo</b></td><td>Sí</td><td>No hace falta, pero guarda antes una copia</td></tr>
<tr><td>Cuenta personal al plan de tu empresa, <b>otro correo</b></td><td>No</td><td>Sí</td></tr>
<tr><td>De una cuenta personal a otra (correo nuevo)</td><td>No</td><td>Sí</td></tr>
<tr><td>De la cuenta del trabajo a una personal (dejas la empresa)</td><td>No</td><td>Sí, si tu empresa lo permite</td></tr>
<tr><td>De Claude Team a una cuenta Pro personal</td><td>No</td><td>Sí</td></tr>
</tbody></table></div>

<h2>Opción 1: La migración de Claude (mismo correo, a un plan de empresa)</h2>
<p>Si tu empresa tiene un plan Team o Enterprise y tu cuenta personal usa el correo del trabajo, Claude puede pasarla a la organización. Se empieza desde la web o desde Claude Desktop, no desde las apps del móvil. Según la ayuda de Claude:</p>
<ul>
<li><b>Qué pasa:</b> la mayoría de los chats, los proyectos con sus instrucciones y archivos, la mayoría de los archivos subidos y la memoria de Claude (salvo que tu organización tenga la memoria desactivada).</li>
<li><b>Qué no pasa:</b> las habilidades personalizadas, las conexiones con otras apps, los archivos de más de 11 MB dentro de proyectos, los chats demasiado grandes y los enlaces públicos a chats y artefactos, entre otras cosas.</li>
<li><b>No hay vuelta atrás:</b> en cuanto pulsas "Move now" no se puede deshacer. Tu cuenta personal se cierra y lo que no se haya pasado se borra.</li>
<li><b>Tu empresa lo puede ver:</b> la organización tiene acceso a lo que pasas.</li>
</ul>
<p>Como lo que no pasa se borra, guarda antes una copia completa: Ferry → <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b> → <b>Guardar toda la cuenta</b>.</p>

<h2>Opción 2: Migrar a cualquier cuenta con Ferry</h2>
<ol>
<li><b>Guarda la cuenta antigua.</b> Abre claude.ai con la cuenta antigua, abre Ferry y elige <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b> → <b>Guardar toda la cuenta</b>. Te queda un ZIP: una carpeta por cada uno de tus proyectos (instrucciones, archivos, memoria y chats), el resto de chats como archivos Markdown y tu memoria.</li>
<li><b>Entra en la cuenta nueva.</b> Puede tener cualquier correo.</li>
<li><b>Tráelo.</b> Abre Ferry, elige <b>Traer a esta cuenta</b> y selecciona el ZIP. Marca los proyectos que quieras y los chats con los que quieres seguir trabajando.</li>
<li><b>Comprueba y decide.</b> Tu cuenta antigua no se toca. Ciérrala solo cuando lo tengas todo, y guarda el ZIP en un sitio seguro como copia.</li>
</ol>
<p>Una prueba real: el 6 de diciembre de 2026 guardé mi propia cuenta, con 307 chats, en unos 4 o 5 minutos, y el ZIP ocupaba 4,3 MB. Ferry lee los chats de uno en uno para no saturar claude.ai.</p>

<h2>Qué llega a la cuenta nueva</h2>
<ul>
<li><b>Los proyectos</b> se crean de nuevo con sus instrucciones y archivos.</li>
<li><b>Los chats que elijas</b> se abren como chats nuevos con la conversación antigua adjunta y su título original, para que Claude la lea y sigas donde lo dejaste. Hasta 30 cada vez, y cada uno gasta un mensaje.</li>
<li><b>El resto de chats</b> se quedan en el ZIP como archivos Markdown que puedes abrir, buscar o traer más adelante.</li>
<li><b>Tu memoria</b> puede venir como un archivo que Claude lee en cada proyecto, si la marcas.</li>
</ul>
<p>Claude no deja a ninguna herramienta recrear los chats antiguos tal cual, así que llegan como chats nuevos que llevan la conversación antigua. Las imágenes y los PDF que subiste dentro de los chats no se copian, solo su nombre.</p>

<h2>Preguntas</h2>
<h3>¿Soporte de Claude puede migrar mi cuenta?</h3>
<p>Entre cuentas personales, no: Anthropic dice que no lo permite.</p>
<h3>¿Qué pasa con mi suscripción Pro?</h3>
<p>El plan va con la cuenta. Con la migración de Claude a un plan de empresa, la ayuda de Claude dice que las compras directas se cancelan con un reembolso proporcional (las suscripciones de la App Store las cancelas tú). Con Ferry, cancela el plan en la cuenta antigua y vuelve a suscribirte en la nueva si lo necesitas.</p>
<h3>¿Mis datos pasan por los servidores de Ferry?</h3>
<p>No. Ferry funciona en tu navegador y guarda el ZIP directamente en tu ordenador.</p>
<h3>¿Puedo migrar desde el móvil?</h3>
<p>No. Ferry es una extensión de Chrome, así que usa un ordenador. La migración de Claude tampoco se puede empezar desde las apps del móvil.</p>
"""),
}

# 6. Export all chats (19 Dec 2026). Targets "export all Claude chats / backup Claude chats / download chat history".
# Facts from Claude's help center (checked 19 Dec 2026): Settings > Privacy > Export data, web or Desktop only; emailed link
# that expires after 24 hours and may work only once; ZIP files (large exports split); no original uploaded files; not importable.
G3['export-all-claude-chats'] = {
 'en': _mk('en', 'export-all-claude-chats', 'exportar-todos-los-chats-de-claude',
  updated='Updated 19 December 2026 · By Alex, who made Ferry', date='2026-12-19',
  title='How to export all your Claude chats at once (2026)',
  desc="Two ways to export every Claude chat: Claude's data export (a ZIP by email, for your records) or Ferry, which saves all your chats and projects as readable Markdown files in minutes.",
  h1='How to export all your Claude chats (and keep a backup)',
  lead='You want a copy of every conversation: as a backup, before you close an account, or to read and search them outside Claude. There are two ways, and they give you very different files.',
  cta_h='Back up your whole account now',
  body="""
<h2>Short answer</h2>
<p>Claude's own export (Settings → Privacy → Export data) emails you a download link with your whole account's data. It's fine to keep for your records, but it's made for programs rather than for reading, it leaves out the files you uploaded, and it can't be imported into another account. If you want every chat as a readable file, organised by project and ready to bring into another account, save the whole account with Ferry.</p>

<h2>Option 1: Claude's data export (free)</h2>
<ol>
<li>On the web or in Claude Desktop, go to <b>Settings → Privacy</b> and click <b>Export data</b>. It can't be done from the iOS or Android apps.</li>
<li>Wait for the email. Claude sends a download link to your account's address.</li>
<li>Download it the same day: the link expires after 24 hours, may only work once, and you need to be signed in.</li>
</ol>
<p>What you get, according to Claude's help center: ZIP files (a large export can be split into several) with your conversations and account data. The original files you uploaded aren't included, and artifacts appear only as a list of links. Anthropic says the export can't be imported into another personal Claude account.</p>
<p><b>On a Team or Enterprise plan</b>, members can only export their own data if an owner has turned it on; otherwise ask the Primary Owner.</p>

<h2>Option 2: Every chat as Markdown with Ferry (10 free, all with Pro)</h2>
<ol>
<li>Install Ferry and open claude.ai.</li>
<li>Open Ferry and choose <b>Take from this account</b> → <b>Whole account</b> → <b>Save the whole account</b>.</li>
<li>Keep the tab open while it works. When it finishes, the ZIP is in your Downloads.</li>
</ol>
<p>Inside the ZIP there's a folder for each of your projects, with its instructions, files, memory and chats, then every other chat as a Markdown file and your account's memory. Markdown opens in any text editor and in note apps like Obsidian or Notion, so you can read and search your chats straight away.</p>
<p>A real run: on 6 December 2026 my own account, with 307 chats, took about 4 to 5 minutes and the ZIP weighed 4.3 MB.</p>
<p>Two limits: images and PDFs you uploaded inside chats aren't included, only their names, and Ferry only saves projects you own, not ones shared with you by your organisation.</p>

<h2>Which one should you use?</h2>
<div class="tabla"><table>
<thead><tr><th></th><th>Claude's export</th><th>Ferry</th></tr></thead>
<tbody>
<tr><td>How it arrives</td><td>Link by email, valid 24 hours</td><td>Straight to your Downloads</td></tr>
<tr><td>Easy to read</td><td>No, it's a data file for programs</td><td>Yes, one Markdown file per chat</td></tr>
<tr><td>Grouped by project</td><td>Anthropic doesn't say</td><td>Yes, with instructions and files</td></tr>
<tr><td>Files you uploaded in chats</td><td>No</td><td>No, only their names</td></tr>
<tr><td>Bring into another Claude account</td><td>No</td><td>Yes</td></tr>
</tbody></table></div>
<p>For a complete record, do both: they don't get in each other's way.</p>

<h2>Just one chat?</h2>
<p>Open the chat on claude.ai and press <b>Download</b> (the button with the Ferry boat, next to Share). More in <a href="../export-claude-chat/">how to export a single Claude chat</a>.</p>

<h2>Keep your backup up to date</h2>
<p>A backup only helps if it's recent. Save your account again every few weeks, or before any change of plan or account. I'm also building an <a href="../../#backup">automatic weekly backup</a>, so it happens without you thinking about it.</p>

<h2>Questions</h2>
<h3>Does Claude's export include my projects?</h3>
<p>Claude's help center doesn't say. Ferry saves each of your projects with its instructions, files and chats.</p>
<h3>Can I export all my chats from my phone?</h3>
<p>No. Claude's export can't be run from the mobile apps, and Ferry is a Chrome extension.</p>
<h3>Where do my chats go?</h3>
<p>To your computer. Ferry runs in your browser, and your chats don't go through any Ferry server.</p>
"""),
 'es': _mk('es', 'export-all-claude-chats', 'exportar-todos-los-chats-de-claude',
  updated='Actualizada el 19 de diciembre de 2026 · Por Alex, el creador de Ferry', date='2026-12-19',
  title='Cómo exportar todos tus chats de Claude de una vez (2026)',
  desc='Dos formas de exportar todos tus chats de Claude: la exportación de Claude (un ZIP por correo, para guardar) o Ferry, que guarda todos tus chats y proyectos en archivos Markdown legibles en minutos.',
  h1='Cómo exportar todos tus chats de Claude (y tener una copia)',
  lead='Quieres una copia de todas tus conversaciones: por seguridad, antes de cerrar una cuenta o para leerlas y buscarlas fuera de Claude. Hay dos formas, y te dan archivos muy distintos.',
  cta_h='Guarda toda tu cuenta ahora',
  body="""
<h2>Respuesta corta</h2>
<p>La exportación de Claude (Configuración → Privacidad → Exportar datos) te manda por correo un enlace con los datos de toda tu cuenta. Sirve para guardarla, pero está pensada para programas y no para leerla, no incluye los archivos que subiste y no se puede importar en otra cuenta. Si quieres cada chat en un archivo legible, ordenado por proyectos y listo para llevarlo a otra cuenta, guarda toda la cuenta con Ferry.</p>

<h2>Opción 1: La exportación de Claude (gratis)</h2>
<ol>
<li>En la web o en Claude Desktop, ve a <b>Configuración → Privacidad</b> y pulsa <b>Exportar datos</b>. No se puede hacer desde las apps de iOS o Android.</li>
<li>Espera el correo. Claude manda un enlace de descarga al correo de tu cuenta.</li>
<li>Descárgalo el mismo día: el enlace caduca a las 24 horas, puede que solo funcione una vez y tienes que tener la sesión iniciada.</li>
</ol>
<p>Qué recibes, según la ayuda de Claude: archivos ZIP (una exportación grande puede venir en varios) con tus conversaciones y los datos de tu cuenta. Los archivos originales que subiste no se incluyen, y los artefactos solo aparecen como una lista de enlaces. Anthropic dice que la exportación no se puede importar en otra cuenta personal de Claude.</p>
<p><b>En un plan Team o Enterprise</b>, los miembros solo pueden exportar sus datos si un propietario lo ha activado; si no, pídeselo al propietario principal.</p>

<h2>Opción 2: Todos los chats en Markdown con Ferry (10 gratis, todos con Pro)</h2>
<ol>
<li>Instala Ferry y abre claude.ai.</li>
<li>Abre Ferry y elige <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b> → <b>Guardar toda la cuenta</b>.</li>
<li>Deja la pestaña abierta mientras trabaja. Cuando acabe, el ZIP está en Descargas.</li>
</ol>
<p>Dentro del ZIP hay una carpeta por cada uno de tus proyectos, con sus instrucciones, archivos, memoria y chats, luego el resto de chats como archivos Markdown y la memoria de tu cuenta. Markdown se abre con cualquier editor de texto y en apps de notas como Obsidian o Notion, así que puedes leer y buscar tus chats al momento.</p>
<p>Una prueba real: el 6 de diciembre de 2026 mi propia cuenta, con 307 chats, tardó unos 4 o 5 minutos y el ZIP ocupaba 4,3 MB.</p>
<p>Dos límites: las imágenes y los PDF que subiste dentro de los chats no se incluyen, solo su nombre, y Ferry solo guarda los proyectos que son tuyos, no los que te comparte tu organización.</p>

<h2>¿Cuál te conviene?</h2>
<div class="tabla"><table>
<thead><tr><th></th><th>Exportación de Claude</th><th>Ferry</th></tr></thead>
<tbody>
<tr><td>Cómo llega</td><td>Enlace por correo, válido 24 horas</td><td>Directo a tus Descargas</td></tr>
<tr><td>Fácil de leer</td><td>No, es un archivo de datos para programas</td><td>Sí, un archivo Markdown por chat</td></tr>
<tr><td>Ordenado por proyectos</td><td>Anthropic no lo dice</td><td>Sí, con instrucciones y archivos</td></tr>
<tr><td>Archivos subidos en los chats</td><td>No</td><td>No, solo su nombre</td></tr>
<tr><td>Llevarlo a otra cuenta de Claude</td><td>No</td><td>Sí</td></tr>
</tbody></table></div>
<p>Para tener una copia completa, haz las dos: no se molestan entre sí.</p>

<h2>¿Solo un chat?</h2>
<p>Abre el chat en claude.ai y pulsa <b>Descargar</b> (el botón con el barco de Ferry, al lado de Compartir). Más en <a href="../exportar-un-chat-de-claude/">cómo exportar un solo chat de Claude</a>.</p>

<h2>Mantén tu copia al día</h2>
<p>Una copia solo sirve si es reciente. Vuelve a guardar tu cuenta cada pocas semanas, o antes de cualquier cambio de plan o de cuenta. También estoy preparando una <a href="../../#backup">copia automática semanal</a>, para que se haga sola sin que tengas que pensar en ello.</p>

<h2>Preguntas</h2>
<h3>¿La exportación de Claude incluye mis proyectos?</h3>
<p>La ayuda de Claude no lo dice. Ferry guarda cada uno de tus proyectos con sus instrucciones, archivos y chats.</p>
<h3>¿Puedo exportar todos mis chats desde el móvil?</h3>
<p>No. La exportación de Claude no se puede hacer desde las apps del móvil, y Ferry es una extensión de Chrome.</p>
<h3>¿Adónde van mis chats?</h3>
<p>A tu ordenador. Ferry funciona en tu navegador, y tus chats no pasan por ningún servidor de Ferry.</p>
"""),
}

# Links between all guides
TODAS_GUIAS = [
 ('move-claude-projects-to-another-account', 'mover-proyectos-de-claude-a-otra-cuenta', 'How to move Claude projects to another account', 'Cómo mover proyectos de Claude a otra cuenta'),
 ('move-claude-chats-to-another-account', 'mover-chats-de-claude-a-otra-cuenta', 'How to move your Claude chats to another account', 'Cómo mover tus chats de Claude a otra cuenta'),
 ('migrate-claude-account', 'migrar-cuenta-de-claude', 'How to migrate your Claude account, even to a different email', 'Cómo migrar tu cuenta de Claude, aunque tenga otro correo'),
 ('export-all-claude-chats', 'exportar-todos-los-chats-de-claude', 'How to export all your Claude chats at once', 'Cómo exportar todos tus chats de Claude de una vez'),
 ('change-claude-email', 'cambiar-el-correo-de-claude', 'How to change your Claude email and keep your chats', 'Cómo cambiar el correo de Claude sin perder tus chats'),
 ('save-claude-chats-before-leaving-company', 'guardar-chats-de-claude-antes-de-dejar-la-empresa', 'Leaving your company: save your Claude chats and projects', 'Dejas la empresa: guarda tus chats y proyectos de Claude'),
 ('claude-team-to-pro', 'pasar-de-claude-team-a-pro', 'How to move from Claude Team to a personal Pro account', 'Cómo pasar de Claude Team a una cuenta Pro personal'),
 ('export-claude-chat', 'exportar-un-chat-de-claude', 'How to export a single Claude chat', 'Cómo exportar un solo chat de Claude'),
]
def _mas_guias(lang, propia):
    li = ''
    for en, es, t_en, t_es in TODAS_GUIAS:
        slug, texto = (en, t_en) if lang == 'en' else (es, t_es)
        if slug != propia:
            li += f'<li><a href="../{slug}/">{texto}</a></li>'
    return f'<h2>{"More guides" if lang == "en" else "Más guías"}</h2><ul>{li}</ul>'

G['en']['related'] = _mas_guias('en', 'move-claude-projects-to-another-account')
G['es']['related'] = _mas_guias('es', 'mover-proyectos-de-claude-a-otra-cuenta')
G2['en']['related'] = _mas_guias('en', 'move-claude-chats-to-another-account')
G2['es']['related'] = _mas_guias('es', 'mover-chats-de-claude-a-otra-cuenta')
G3_RUTAS = []
for en, es, _t1, _t2 in TODAS_GUIAS[2:]:
    G3[en]['en']['related'] = _mas_guias('en', en)
    G3[en]['es']['related'] = _mas_guias('es', es)
    G3_RUTAS += [(('guides', en), G3[en]['en']), (('es', 'guias', es), G3[en]['es'])]

# ---------- Página con todas las guías (16 Dec 2026) ----------
T['en']['nav_guides'] = 'Guides'; T['en']['guides_url'] = 'guides/'
T['es']['nav_guides'] = 'Guías'; T['es']['guides_url'] = 'guias/'

RESUMENES = {
 'move-claude-chats-to-another-account': ('Yes, you can: save every chat and keep using the ones you need, even with a different email.', 'Sí se puede: guarda todos tus chats y sigue usando los que necesites, aunque tengas otro correo.'),
 'move-claude-projects-to-another-account': ('Move a project with its instructions, files, memory and chats.', 'Mueve un proyecto con sus instrucciones, archivos, memoria y chats.'),
 'change-claude-email': ("Claude can't change it. Switch to a new email without losing anything.", 'Claude no deja cambiarlo. Pasa a un correo nuevo sin perder nada.'),
 'save-claude-chats-before-leaving-company': ('Your work account is closing. Save what you can keep before your last day.', 'Tu cuenta del trabajo se cierra. Guarda lo que puedas llevarte antes de tu último día.'),
 'claude-team-to-pro': ("Claude only moves accounts into a team. Here's how to go the other way.", 'Claude solo mueve cuentas hacia un equipo. Así se hace al revés.'),
 'export-claude-chat': ('Save any chat as a Markdown file in seconds.', 'Guarda cualquier chat como archivo Markdown en segundos.'),
 'migrate-claude-account': ("Claude only migrates into a company plan with the same email. How to do it in every other case.", 'Claude solo migra a un plan de empresa con el mismo correo. Así se hace en todos los demás casos.'),
 'export-all-claude-chats': ('Every chat and project as readable files, in minutes. Compared with Claude\'s own export.', 'Todos tus chats y proyectos en archivos legibles, en minutos. Comparado con la exportación de Claude.'),
}
def _indice(lang):
    filas = ''
    for en, es, t_en, t_es in TODAS_GUIAS:
        slug, titulo, resumen = (en, t_en, RESUMENES[en][0]) if lang == 'en' else (es, t_es, RESUMENES[en][1])
        filas += f'<tr><td><a href="{slug}/"><b>{titulo}</b></a><br>{resumen}</td></tr>'
    return f'<div class="tabla"><table><tbody>{filas}</tbody></table></div>'
GI = {
 'en': dict(lang='en', base='../', home='../', other='../es/guias/', other_lang='es', other_name='Español',
   canon='https://getferry.net/guides/', alt_en='https://getferry.net/guides/', alt_es='https://getferry.net/es/guias/', date='2026-12-16',
   title='Guides: move, back up and export your Claude chats and projects · Ferry',
   desc='Step-by-step guides to migrate your Claude account, move chats and projects to another account, export all your chats, change your Claude email or leave a company account.',
   add='Add to Chrome', updated='Updated 16 December 2026', h1='Guides',
   lead='Moving to another Claude account, changing your email, leaving a company account or saving a single chat: what Claude lets you do, and how to do the rest.',
   body=_indice('en'), related='',
   cta_h='Move your account with Ferry', cta_p='Free plan, no sign-up, and it runs in your browser.', cta="Add to Chrome for free",
   foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy', privacy='../privacy.html'),
 'es': dict(lang='es', base='../../', home='../', other='../../guides/', other_lang='en', other_name='English',
   canon='https://getferry.net/es/guias/', alt_en='https://getferry.net/guides/', alt_es='https://getferry.net/es/guias/', date='2026-12-16',
   title='Guías: mover, guardar y exportar tus chats y proyectos de Claude · Ferry',
   desc='Guías paso a paso para migrar tu cuenta de Claude, mover chats y proyectos a otra cuenta, exportar todos tus chats, cambiar el correo de Claude o dejar una cuenta de empresa.',
   add='Añadir a Chrome', updated='Actualizadas el 16 de diciembre de 2026', h1='Guías',
   lead='Pasar a otra cuenta de Claude, cambiar el correo, dejar la cuenta de la empresa o guardar un solo chat: qué te deja hacer Claude y cómo hacer el resto.',
   body=_indice('es'), related='',
   cta_h='Mueve tu cuenta con Ferry', cta_p='Plan gratis, sin registro y funciona en tu navegador.', cta='Añadir a Chrome gratis',
   foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad', privacy='../../privacy.html#es'),
}
G3_RUTAS += [(('guides',), GI['en']), (('es', 'guias'), GI['es'])]

def guide(g):
    b = g['base']
    return f'''<!doctype html>
<html lang="{g['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{g['title']}</title>
<meta name="description" content="{g['desc']}">
<link rel="canonical" href="{g['canon']}">
<link rel="alternate" hreflang="en" href="{g['alt_en']}">
<link rel="alternate" hreflang="es" href="{g['alt_es']}">
<meta property="og:type" content="article">
<meta property="og:title" content="{g['title']}">
<meta property="og:description" content="{g['desc']}">
<meta property="og:image" content="https://getferry.net/img/og.png">
<meta property="og:url" content="{g['canon']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F3F4F5">
<link rel="icon" href="{b}icon.png">
<link rel="preload" href="{b}fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}site.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{g['h1']}","inLanguage":"{g['lang']}","dateModified":"{g.get('date', '2026-11-17')}","author":{{"@type":"Organization","name":"Ferry"}},"publisher":{{"@type":"Organization","name":"Ferry","url":"https://getferry.net/"}}}}</script>
</head>
<body>
<div class="envoltura">
  <header class="guia-cabecera">
    <a class="marca" href="{g['home']}"><span>{svg(BARCO, '#F6C90E', '2')}</span>Ferry</a>
    <a class="idioma" href="{g['other']}" lang="{g['other_lang']}" hreflang="{g['other_lang']}">{g['other_name']}</a>
    <a class="boton boton-oscuro boton-pequeno" href="{STORE}">{g['add']}</a>
  </header>
  <main class="guia">
    <article>
      <p class="guia-fecha">{g['updated']}</p>
      <h1>{g['h1']}</h1>
      <p class="guia-entrada">{g['lead']}</p>
      {g['body']}
      {g.get('related', '')}
    </article>
    <aside class="guia-cta">
      <h2>{g['cta_h']}</h2>
      <p>{g['cta_p']}</p>
      <a class="boton boton-amarillo" href="{STORE}">{g['cta']}</a>
    </aside>
  </main>
</div>
<footer class="pie">
  <div class="envoltura">
    <p class="aviso">{g['foot']}</p>
    <a href="{g['privacy']}">{g['foot_priv']}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
</footer>
</body>
</html>
'''

# ---------- Pages the extension opens: welcome (after install) and bye (after uninstall) ----------
# Not in the sitemap and marked noindex. The form posts to /api/feedback (worker.js).
# Each question is (name, input type, question, hint, options). Option values must match MOTIVOS in worker.js.

F = {
 'bye_en': dict(
  lang='en', base='../', home='../', tipo='bye', other='../es/adios/', other_lang='es', other_name='Español', privacy='../privacy.html',
  title='Ferry has been removed', h1='Ferry has been removed',
  lead='Thanks for trying it. Could you tell us why you are leaving? It takes ten seconds.',
  preguntas=[
   ('motivo', 'radio', 'Why did you remove Ferry?', '', [
     ('done', 'I already moved what I needed'), ('broken', 'It did not work or showed an error'),
     ('missing', 'It does not move what I need'), ('hard', 'It was hard to use'),
     ('trust', 'I was not comfortable giving it access'), ('trying', 'I was just trying it'), ('other', 'Something else')]),
  ],
  text_label='What should Ferry do differently?', optional='optional',
  text_ph='What happened, or what was missing.',
  email_label='Your email, if you would like a reply',
  btn='Send', note='Only what you fill in here is sent, and only when you press Send.',
  ok='Thanks for telling us.', need='Pick an option or write a few words first.',
  err='That did not work. Try again or write to support@getferry.net.', mail='Check the email address, or leave it empty.',
  steps_h='', steps=[], open_claude='',
  again='If you need Ferry again, the free plan is still there.', again_link='Add Ferry to Chrome',
  foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy',
 ),
 'bye_es': dict(
  lang='es', base='../../', home='../', tipo='bye', other='../../bye/', other_lang='en', other_name='English', privacy='../../privacy.html#es',
  title='Ferry se ha desinstalado', h1='Ferry se ha desinstalado',
  lead='Gracias por probarlo. ¿Nos dices por qué te vas? Son diez segundos.',
  preguntas=[
   ('motivo', 'radio', '¿Por qué has quitado Ferry?', '', [
     ('done', 'Ya he movido lo que necesitaba'), ('broken', 'No funcionó o dio un error'),
     ('missing', 'No mueve lo que necesito'), ('hard', 'Era difícil de usar'),
     ('trust', 'No me daba confianza darle acceso'), ('trying', 'Solo lo estaba probando'), ('other', 'Otra cosa')]),
  ],
  text_label='¿Qué debería hacer Ferry de otra forma?', optional='opcional',
  text_ph='Qué pasó o qué echaste en falta.',
  email_label='Tu correo, si quieres que te respondamos',
  btn='Enviar', note='Solo se envía lo que rellenes aquí, y solo cuando pulses Enviar.',
  ok='Gracias por contárnoslo.', need='Elige una opción o escribe algo primero.',
  err='No ha funcionado. Prueba otra vez o escribe a support@getferry.net.', mail='Revisa el correo o déjalo vacío.',
  steps_h='', steps=[], open_claude='',
  again='Si vuelves a necesitar Ferry, el plan gratis sigue ahí.', again_link='Añadir Ferry a Chrome',
  foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad',
 ),
 'report_en': dict(
  lang='en', base='../', home='../', tipo='report', other='../es/problema/', other_lang='es', other_name='Español', privacy='../privacy.html',
  title='Report a problem with Ferry', h1='Something went wrong?',
  lead='Tell me what happened and I will fix it. If you leave your email, I will reply.',
  preguntas=[
   ('motivo', 'radio', 'Where did it fail?', '', [
     ('export', 'Saving a project or chat'), ('import', 'Bringing a file into an account'),
     ('chat', 'Continuing a chat'), ('other', 'Something else')]),
  ],
  text_label='What happened?', optional='optional',
  text_ph='What you did, what you expected and what you saw. If there was an error message, paste it here.',
  email_label='Your email, so I can reply', email_req=True,
  btn='Send', note='Only what you fill in here is sent, and only when you press Send.',
  ok='Thanks! I will look into it as soon as I can.', need='Pick an option or write a few words first.',
  err='That did not work. Try again or write to support@getferry.net.', mail='Write a valid email address, so I can reply.',
  steps_h='', steps=[], open_claude='', again='', again_link='',
  foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy',
 ),
 'report_es': dict(
  lang='es', base='../../', home='../', tipo='report', other='../../report/', other_lang='en', other_name='English', privacy='../../privacy.html#es',
  title='Reportar un problema con Ferry', h1='¿Algo ha fallado?',
  lead='Cuéntame qué ha pasado y lo arreglo. Si dejas tu correo, te respondo.',
  preguntas=[
   ('motivo', 'radio', '¿Dónde ha fallado?', '', [
     ('export', 'Al guardar un proyecto o un chat'), ('import', 'Al traer un archivo a una cuenta'),
     ('chat', 'Al continuar un chat'), ('other', 'En otra cosa')]),
  ],
  text_label='¿Qué ha pasado?', optional='opcional',
  text_ph='Qué hiciste, qué esperabas y qué viste. Si salió un mensaje de error, pégalo aquí.',
  email_label='Tu correo, para poder responderte', email_req=True,
  btn='Enviar', note='Solo se envía lo que rellenes aquí, y solo cuando pulses Enviar.',
  ok='¡Gracias! Lo miro lo antes posible.', need='Elige una opción o escribe algo primero.',
  err='No ha funcionado. Prueba otra vez o escribe a support@getferry.net.', mail='Escribe un correo válido, para poder responderte.',
  steps_h='', steps=[], open_claude='', again='', again_link='',
  foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad',
 ),
}

def feedback(f):
    b = f['base']
    pasos = ''
    if f['steps']:
        items = ''.join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in f['steps'])
        pasos = f'''
  <section class="fb-tarjeta" aria-labelledby="fb-pasos">
    <h2 id="fb-pasos">{f['steps_h']}</h2>
    <ol class="fb-pasos">{items}</ol>
    <a class="boton boton-oscuro" href="https://claude.ai">{f['open_claude']}</a>
  </section>'''
    grupos = ''
    for nombre, tipo, pregunta, pista, opciones in f['preguntas']:
        ops = ''.join(f'<label class="fb-op"><input type="{tipo}" name="{nombre}" value="{v}"><span>{t}</span></label>' for v, t in opciones)
        extra = f' <span class="fb-opc">({pista})</span>' if pista else ''
        grupos += f'''
      <fieldset>
        <legend>{pregunta}{extra}</legend>
        <div class="fb-ops">{ops}</div>
      </fieldset>'''
    oferta = ''
    if f.get('oferta'):
        oh, op, ob = f['oferta']
        oferta = f'''
  <section class="fb-tarjeta fb-oferta" aria-labelledby="fb-oferta">
    <h2 id="fb-oferta">{oh}</h2>
    <p class="fb-sub">{op}</p>
    <a class="boton boton-amarillo" href="{f['home']}#pro">{ob}</a>
  </section>'''
    otra = ''
    if f['again']:
        otra = f'<p class="fb-otra" id="fb-otra" hidden>{f["again"]} <a href="{STORE}">{f["again_link"]}</a></p>'
    return f'''<!doctype html>
<html lang="{f['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{f['title']}</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#F3F4F5">
<link rel="icon" href="{b}icon.png">
<link rel="preload" href="{b}fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}site.css">
</head>
<body>
<div class="envoltura fb">
  <header class="guia-cabecera">
    <a class="marca" href="{f['home']}"><span>{svg(BARCO, '#F6C90E', '2')}</span>Ferry</a>
    <a class="idioma" href="{f['other']}" lang="{f['other_lang']}" hreflang="{f['other_lang']}">{f['other_name']}</a>
  </header>
  <main>
  <section class="fb-tarjeta" aria-labelledby="fb-h">
    <h1 id="fb-h">{f['h1']}</h1>
    <p class="fb-entrada">{f['lead']}</p>
    <form class="fb-form" id="fb" novalidate data-tipo="{f['tipo']}" data-mailreq="{'1' if f.get('email_req') else ''}">{grupos}
      <label for="fb-texto">{f['text_label']} <span class="fb-opc">({f['optional']})</span></label>
      <textarea id="fb-texto" name="texto" rows="3" maxlength="2000" placeholder="{f['text_ph']}"></textarea>
      <label for="fb-email">{f['email_label']}{'' if f.get('email_req') else ' <span class="fb-opc">(' + f['optional'] + ')</span>'}</label>
      {'<p class="fb-opc" id="fb-email-pista" style="margin:-4px 0 10px;font-size:14px">' + f['email_hint'] + '</p>' if f.get('email_hint') else ''}
      <input id="fb-email" name="email" type="email" autocomplete="email" maxlength="254"{' required aria-required="true"' if f.get('email_req') else ''}{' aria-describedby="fb-email-pista"' if f.get('email_hint') else ''}>
      <input class="trampa" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="fb-envio">
        <button class="boton boton-oscuro" type="submit">{f['btn']}</button>
        <p class="pro-nota" id="fb-estado" role="status" data-ok="{f['ok']}" data-err="{f['err']}" data-need="{f['need']}" data-mail="{f['mail']}">{f['note']}</p>
      </div>
    </form>
    {otra}
  </section>{oferta}{pasos}
  </main>
</div>
<footer class="pie">
  <div class="envoltura fb">
    <p class="aviso">{f['foot']}</p>
    <a href="{f['privacy']}">{f['foot_priv']}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
</footer>
<script>
(function () {{
  var form = document.getElementById('fb');
  var estado = document.getElementById('fb-estado');
  var boton = form.querySelector('button');
  var v = new URLSearchParams(location.search).get('v') || '';
  // Anonymous count of installs and removals: only pages opened by Ferry carry ?v=.
  // Just the event and Ferry's version are sent (no cookies, nothing about the person).
  if (v && (form.dataset.tipo === 'welcome' || form.dataset.tipo === 'bye')) {{
    try {{
      var clave = 'ferry-contado-' + form.dataset.tipo;
      if (!sessionStorage.getItem(clave)) {{
        sessionStorage.setItem(clave, '1');
        var cuerpo = JSON.stringify({{ tipo: form.dataset.tipo === 'welcome' ? 'install' : 'uninstall', version: v }});
        if (!(navigator.sendBeacon && navigator.sendBeacon('/api/hit', cuerpo))) fetch('/api/hit', {{ method: 'POST', body: cuerpo, keepalive: true }});
      }}
    }} catch (e) {{}}
  }}
  function aviso(texto, clase) {{ estado.textContent = texto; estado.className = 'pro-nota ' + clase; }}
  function marcados(nombre) {{
    return Array.prototype.map.call(form.querySelectorAll('input[name=' + nombre + ']:checked'), function (i) {{ return i.value; }});
  }}
  form.addEventListener('submit', function (ev) {{
    ev.preventDefault();
    var datos = {{ tipo: form.dataset.tipo, motivo: marcados('motivo')[0] || '', porque: marcados('porque')[0] || '', que: marcados('que'), donde: marcados('donde') }};
    var texto = form.texto.value.trim();
    var email = form.email.value.trim();
    if (!datos.motivo && !datos.porque && !datos.que.length && !datos.donde.length && !texto) {{ aviso(estado.dataset.need, 'mal'); return; }}
    var obligatorio = form.dataset.mailreq === '1';
    if ((email || obligatorio) && !(email && form.email.checkValidity())) {{ aviso(estado.dataset.mail, 'mal'); form.email.focus(); return; }}
    datos.texto = texto; datos.email = email; datos.version = v;
    datos.lang = document.documentElement.lang; datos.website = form.website.value;
    boton.disabled = true;
    fetch('/api/feedback', {{ method: 'POST', headers: {{ 'content-type': 'application/json' }}, body: JSON.stringify(datos) }})
      .then(function (r) {{ return r.json().then(function (d) {{ if (!r.ok || !d.ok) throw new Error('x'); }}); }})
      .then(function () {{
        form.hidden = true;
        var gracias = document.createElement('p');
        gracias.className = 'fb-gracias'; gracias.setAttribute('role', 'status'); gracias.tabIndex = -1;
        gracias.textContent = estado.dataset.ok;
        form.parentNode.insertBefore(gracias, form);
        gracias.focus();
        var otra = document.getElementById('fb-otra'); if (otra) otra.hidden = false;
      }})
      .catch(function () {{ aviso(estado.dataset.err, 'mal'); boton.disabled = false; }});
  }});
}})();
</script>
</body>
</html>
'''

# ---------- Welcome page (opened by Ferry right after it is installed) ----------
# One question, answered with one tap. The tap is counted anonymously (/api/hit, why_<option>) and shows
# how to do that with Ferry; an optional "Need a hand?" form (email required) then emails the inbox.
# Option values must match OPCIONES.porque in worker.js.
W = {
 'en': dict(
  lang='en', base='../', home='../', other='../es/bienvenida/', other_lang='es', other_name='Español', privacy='../privacy.html',
  title='Ferry is installed', h1='Ferry is ready', lead='One question and I will show you how to do it.',
  pregunta='What do you want to do with Ferry?',
  opciones=[
   ('move', 'Move my stuff to another Claude account', 'Move everything to another Claude account',
    '<ol><li>Open claude.ai with your old account, click the Ferry icon and choose <b>Take from this account</b> → <b>Whole account</b>.</li><li>Log in with the new account, open Ferry, choose <b>Bring to this account</b> and open the file.</li></ol>',
    ('Step-by-step guide', '../guides/move-claude-chats-to-another-account/')),
   ('backup', 'Save or download my chats', 'Save your chats',
    '<p>Open any chat on claude.ai and press <b>Download</b> (the button with the Ferry boat, next to Share): you get it as a Markdown file. To save your whole account in one go: Ferry → <b>Take from this account</b> → <b>Whole account</b>.</p>',
    ('How to export a chat', '../guides/export-claude-chat/')),
   ('other-ai', 'Take chats to another AI (ChatGPT, Gemini…)', 'Take a chat to ChatGPT, Gemini or another AI',
    '<p>Press <b>Download</b> in the chat (next to Share) and attach the file in ChatGPT, Gemini or any other AI: it will read the whole conversation. Ferry cannot bring chats from other AIs into Claude yet. If you need that, tell me below.</p>',
    ('Open claude.ai', 'https://claude.ai')),
   ('team', 'My team or company is changing accounts', 'Moving several people',
    '<p>Everyone can use Ferry\'s free plan with their own account. If you want help moving the whole team, tell me how many people you are.</p>',
    ('Tell me about your team', '../?de=welcome#teams')),
   ('other', 'Something else', 'Tell me what you need', '<p>Write it below and I will reply.</p>', None),
  ],
  ayuda_h='Need a hand?', text_label='If something does not work or you are missing something, tell me', optional='optional',
  text_ph='What you want to do, in your own words.', email_label='Your email, so I can reply',
  btn='Send', note='Only sent when you press Send. I will not share your email or send you spam.',
  ok='Thanks! I will reply soon.', need='Choose an option first.', mail='Write a valid email address, so I can reply.',
  err='That did not work. Try again or write to support@getferry.net.',
  fija='Tip: pin Ferry (puzzle icon at the top right of Chrome) so it is always one click away.',
  foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy',
 ),
 'es': dict(
  lang='es', base='../../', home='../', other='../../welcome/', other_lang='en', other_name='English', privacy='../../privacy.html#es',
  title='Ferry está instalado', h1='Ferry ya está listo', lead='Una sola pregunta y te enseño cómo hacerlo.',
  pregunta='¿Para qué vas a usar Ferry?',
  opciones=[
   ('move', 'Pasar mis cosas a otra cuenta de Claude', 'Pásalo todo a otra cuenta de Claude',
    '<ol><li>Abre claude.ai con la cuenta antigua, pulsa el icono de Ferry y elige <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b>.</li><li>Entra con la cuenta nueva, abre Ferry, elige <b>Traer a esta cuenta</b> y abre el archivo.</li></ol>',
    ('Guía paso a paso', '../guias/mover-chats-de-claude-a-otra-cuenta/')),
   ('backup', 'Guardar o descargar mis chats', 'Guarda tus chats',
    '<p>Abre cualquier chat en claude.ai y pulsa <b>Descargar</b> (el botón con el barco de Ferry, al lado de Compartir): te lo llevas en un archivo Markdown. Para guardar toda la cuenta de una vez: Ferry → <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b>.</p>',
    ('Cómo exportar un chat', '../guias/exportar-un-chat-de-claude/')),
   ('other-ai', 'Llevar chats a otra IA (ChatGPT, Gemini…)', 'Lleva un chat a ChatGPT, Gemini u otra IA',
    '<p>Pulsa <b>Descargar</b> en el chat (al lado de Compartir) y adjunta el archivo en ChatGPT, Gemini o cualquier otra IA: leerá toda la conversación. Ferry todavía no trae chats de otras IAs a Claude. Si lo necesitas, dímelo aquí abajo.</p>',
    ('Abrir claude.ai', 'https://claude.ai')),
   ('team', 'Mi equipo o empresa cambia de cuenta', 'Si sois varias personas',
    '<p>Cada persona puede usar el plan gratis de Ferry con su cuenta. Si queréis ayuda para mover a todo el equipo, cuéntame cuántas personas sois.</p>',
    ('Cuéntame lo de tu equipo', '../?de=welcome#teams')),
   ('other', 'Otra cosa', 'Cuéntame qué necesitas', '<p>Escríbelo aquí abajo y te respondo.</p>', None),
  ],
  ayuda_h='¿Te ayudo?', text_label='Si algo no te funciona o echas algo en falta, cuéntamelo', optional='opcional',
  text_ph='Lo que quieres hacer, con tus palabras.', email_label='Tu correo, para poder responderte',
  btn='Enviar', note='Solo se envía si pulsas Enviar. No compartimos tu correo ni te mandamos spam.',
  ok='¡Gracias! Te respondo pronto.', need='Elige una opción primero.', mail='Escribe un correo válido, para poder responderte.',
  err='No ha funcionado. Prueba otra vez o escribe a support@getferry.net.',
  fija='Consejo: fija Ferry (icono del puzle, arriba a la derecha de Chrome) para tenerlo siempre a un clic.',
  foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad',
 ),
}

def bienvenida(w):
    b = w['base']
    ops = ''.join(f'<label class="fb-op"><input type="radio" name="porque" value="{v}"><span>{t}</span></label>' for v, t, *_ in w['opciones'])
    pistas = ''
    for v, _t, h, cuerpo, enlace in w['opciones']:
        boton = f'<a class="boton boton-oscuro" href="{enlace[1]}">{enlace[0]}</a>' if enlace else ''
        pistas += f'''
        <div class="bv-pista" data-para="{v}" hidden>
          <h2>{h}</h2>
          {cuerpo}
          {boton}
        </div>'''
    return f'''<!doctype html>
<html lang="{w['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{w['title']}</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#F3F4F5">
<link rel="icon" href="{b}icon.png">
<link rel="preload" href="{b}fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}site.css">
</head>
<body>
<div class="envoltura fb">
  <header class="guia-cabecera">
    <a class="marca" href="{w['home']}"><span>{svg(BARCO, '#F6C90E', '2')}</span>Ferry</a>
    <a class="idioma" href="{w['other']}" lang="{w['other_lang']}" hreflang="{w['other_lang']}">{w['other_name']}</a>
  </header>
  <main>
  <section class="fb-tarjeta" aria-labelledby="fb-h">
    <h1 id="fb-h">{w['h1']}</h1>
    <p class="fb-entrada">{w['lead']}</p>
    <form class="fb-form" id="fb" novalidate>
      <fieldset>
        <legend>{w['pregunta']}</legend>
        <div class="fb-ops bv-ops">{ops}</div>
      </fieldset>
      <div id="bv-sigue" hidden>{pistas}
        <div class="bv-ayuda">
          <h2>{w['ayuda_h']}</h2>
          <label for="fb-texto">{w['text_label']} <span class="fb-opc">({w['optional']})</span></label>
          <textarea id="fb-texto" name="texto" rows="2" maxlength="2000" placeholder="{w['text_ph']}"></textarea>
          <label for="fb-email">{w['email_label']}</label>
          <input id="fb-email" name="email" type="email" autocomplete="email" maxlength="254" required aria-required="true">
          <input class="trampa" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
          <div class="fb-envio">
            <button class="boton boton-oscuro" type="submit">{w['btn']}</button>
            <p class="pro-nota" id="fb-estado" role="status" data-ok="{w['ok']}" data-err="{w['err']}" data-need="{w['need']}" data-mail="{w['mail']}">{w['note']}</p>
          </div>
        </div>
      </div>
    </form>
    <p class="bv-fija">{w['fija']}</p>
  </section>
  </main>
</div>
<footer class="pie">
  <div class="envoltura fb">
    <p class="aviso">{w['foot']}</p>
    <a href="{w['privacy']}">{w['foot_priv']}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
</footer>
<script>
(function () {{
  var form = document.getElementById('fb');
  var sigue = document.getElementById('bv-sigue');
  var ayuda = sigue.querySelector('.bv-ayuda');
  var estado = document.getElementById('fb-estado');
  var boton = form.querySelector('button');
  var v = new URLSearchParams(location.search).get('v') || '';
  // Anonymous counts, only on the page Ferry opens after install (it carries ?v=): the install itself,
  // and the first option tapped. Just the event and Ferry's version are sent (no cookies, nothing about the person).
  function contar(tipo) {{
    if (!v) return;
    try {{
      var clave = 'ferry-contado-' + (tipo === 'install' ? 'welcome' : 'why');
      if (sessionStorage.getItem(clave)) return;
      sessionStorage.setItem(clave, '1');
      var cuerpo = JSON.stringify({{ tipo: tipo, version: v }});
      if (!(navigator.sendBeacon && navigator.sendBeacon('/api/hit', cuerpo))) fetch('/api/hit', {{ method: 'POST', body: cuerpo, keepalive: true }});
    }} catch (e) {{}}
  }}
  contar('install');
  function elegida() {{ var i = form.querySelector('input[name=porque]:checked'); return i ? i.value : ''; }}
  form.addEventListener('change', function (ev) {{
    if (ev.target.name !== 'porque') return;
    var valor = ev.target.value;
    sigue.hidden = false;
    Array.prototype.forEach.call(sigue.querySelectorAll('.bv-pista'), function (d) {{ d.hidden = d.dataset.para !== valor; }});
    contar('why_' + valor);
  }});
  function aviso(texto) {{ estado.textContent = texto; estado.className = 'pro-nota mal'; }}
  form.addEventListener('submit', function (ev) {{
    ev.preventDefault();
    var porque = elegida();
    var email = form.email.value.trim();
    if (!porque) {{ aviso(estado.dataset.need); return; }}
    if (!email || !form.email.checkValidity()) {{ aviso(estado.dataset.mail); form.email.focus(); return; }}
    boton.disabled = true;
    var datos = {{ tipo: 'welcome', porque: porque, texto: form.texto.value.trim(), email: email, version: v, lang: document.documentElement.lang, website: form.website.value }};
    fetch('/api/feedback', {{ method: 'POST', headers: {{ 'content-type': 'application/json' }}, body: JSON.stringify(datos) }})
      .then(function (r) {{ return r.json().then(function (d) {{ if (!r.ok || !d.ok) throw new Error('x'); }}); }})
      .then(function () {{
        ayuda.innerHTML = '';
        var gracias = document.createElement('p');
        gracias.className = 'fb-gracias'; gracias.setAttribute('role', 'status'); gracias.tabIndex = -1;
        gracias.textContent = estado.dataset.ok;
        ayuda.appendChild(gracias);
        gracias.focus();
      }})
      .catch(function () {{ aviso(estado.dataset.err); boton.disabled = false; }});
  }});
}})();
</script>
</body>
</html>
'''

# ---------- "Automatic backup · Pro" page (opened from Ferry's "I'm interested" button) ----------
# Nothing is sold yet: it measures interest in hypothesis B (automatic backup). Opening it from Ferry
# (?v=&de=) is counted anonymously as pro_view_<place>; the email form posts to /api/pro.
P = {
 'en': dict(
  lang='en', base='../', home='../', other='../es/pro/', other_lang='es', other_name='Español', privacy='../privacy.html',
  title='Ferry Pro: all your chats and projects, with automatic backup', tag='Pro · Coming soon',
  h1='Your Claude account, saved by itself every week',
  lead='Ferry Pro removes the limits of the free plan and makes a copy of your whole account (chats, projects and memory) every week, without you having to remember. If you ever lose access or switch accounts, you have everything.',
  plan_free='Free', plan_pro='Pro',
  plan=[('Chats you can save', '10 in total', 'No limit'), ('Projects, with their files', '2 in total', 'No limit'),
        ('Your memory', True, True), ('Bring them to another account', True, True), ('Automatic backup every week', False, '<span class="pronto">Coming soon</span>')],
  refund='7-day refund. The free plan needs no sign-up.',
  items=['Every week, or every day if you prefer', 'Everything: chats, projects with their files, and memory',
         'Saved on your computer: your chats never go through a Ferry server', 'Bring it to any other account with Ferry'],
  price='$3', per='a month', alt='or $24 a year',
  semanas=[('Mon 4 Jan', 'Saved', '312 chats', True), ('Mon 11 Jan', 'Saved', '318 chats', True),
           ('Mon 18 Jan', 'Saved', '325 chats', True), ('Mon 25 Jan', 'Next backup', 'in 3 days', False)],
  soon='Pro is not on sale yet. Leave your email and I will tell you when it launches. Already at the free limit? Unlock Pro for free from inside Ferry until then.',
  label='Your email', btn='Notify me', note='One email when it is ready. Nothing else.',
  ok="You're on the list! I'll let you know as soon as it's ready.", err='That did not work. Check the email or write to support@getferry.net.',
  free='Free plan: 10 chats and 2 projects in total, plus your memory, at no cost. In Ferry: <b>Take from this account</b> → <b>Whole account</b>.',
  foot='Ferry is an independent tool, not affiliated with Anthropic. Claude is a trademark of Anthropic.', foot_priv='Privacy policy',
 ),
 'es': dict(
  lang='es', base='../../', home='../', other='../../pro/', other_lang='en', other_name='English', privacy='../../privacy.html#es',
  title='Ferry Pro: todos tus chats y proyectos, con copia automática', tag='Pro · Próximamente',
  h1='Tu cuenta de Claude, guardada sola cada semana',
  lead='Ferry Pro quita los límites del plan gratis y hace una copia de toda tu cuenta (chats, proyectos y memoria) cada semana, sin que tengas que acordarte. Si un día pierdes el acceso o cambias de cuenta, lo tienes todo.',
  plan_free='Gratis', plan_pro='Pro',
  plan=[('Chats que puedes guardar', '10 en total', 'Sin límite'), ('Proyectos, con sus archivos', '2 en total', 'Sin límite'),
        ('Tu memoria', True, True), ('Llevarlos a otra cuenta', True, True), ('Copia automática cada semana', False, '<span class="pronto">Próximamente</span>')],
  refund='Devolución en 7 días. El plan gratis no pide registro.',
  items=['Cada semana, o cada día si lo prefieres', 'Todo: chats, proyectos con sus archivos y la memoria',
         'Se guarda en tu ordenador: tus chats no pasan por ningún servidor de Ferry', 'La traes a cualquier otra cuenta con Ferry'],
  price='3 €', per='al mes', alt='o 24 € al año',
  semanas=[('Lun 4 ene', 'Guardada', '312 chats', True), ('Lun 11 ene', 'Guardada', '318 chats', True),
           ('Lun 18 ene', 'Guardada', '325 chats', True), ('Lun 25 ene', 'Próxima copia', 'dentro de 3 días', False)],
  soon='Pro todavía no está a la venta. Déjame tu correo y te aviso cuando salga. ¿Ya has llegado al límite gratis? Desbloquea Pro gratis desde Ferry hasta entonces.',
  label='Tu correo', btn='Avisarme', note='Un único correo cuando esté lista. Nada más.',
  ok='¡Apuntado! Te aviso en cuanto esté lista.', err='No ha funcionado. Revisa el correo o escribe a support@getferry.net.',
  free='Plan gratis: 10 chats y 2 proyectos en total, más tu memoria, sin pagar nada. En Ferry: <b>Llevar desde esta cuenta</b> → <b>Toda la cuenta</b>.',
  foot='Ferry es una herramienta independiente, no afiliada a Anthropic. Claude es una marca de Anthropic.', foot_priv='Política de privacidad',
 ),
}

def pro_page(t):
    b = t['base']
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#F6C90E">
<link rel="icon" href="{b}icon.png">
<link rel="preload" href="{b}fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{b}site.css">
</head>
<body class="landing">
<header class="barra">
  <nav>
    <a class="marca" href="{t['home']}"><span>{svg(BARCO, '#F6C90E', '2')}</span>Ferry</a>
    <a class="idioma solo" href="{t['other']}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other_name']}</a>
  </nav>
</header>
<main class="lienzo">
  {banda_backup(t, titulo_h1=True)}
  <p class="pro-gratis">{t['free']}</p>
</main>
<footer class="pie">
  <div class="lienzo">
    <p class="aviso">{t['foot']}</p>
    <a href="{t['privacy']}">{t['foot_priv']}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
</footer>
<script>{JS_BACKUP}</script>
</body>
</html>
'''

here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, 'es'), exist_ok=True)
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8').write(page(T['en']))
open(os.path.join(here, 'es', 'index.html'), 'w', encoding='utf-8').write(page(T['es']))
for ruta, g in [(('guides', 'move-claude-projects-to-another-account'), G['en']), (('es', 'guias', 'mover-proyectos-de-claude-a-otra-cuenta'), G['es']), (('guides', 'move-claude-chats-to-another-account'), G2['en']), (('es', 'guias', 'mover-chats-de-claude-a-otra-cuenta'), G2['es'])] + G3_RUTAS:
    d = os.path.join(here, *ruta)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(guide(g))
for ruta, t in [(('pro',), P['en']), (('es', 'pro'), P['es'])]:
    d = os.path.join(here, *ruta)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(pro_page(t))
for ruta, w in [(('welcome',), W['en']), (('es', 'bienvenida'), W['es'])]:
    d = os.path.join(here, *ruta)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(bienvenida(w))
for ruta, f in [(('bye',), F['bye_en']), (('es', 'adios'), F['bye_es']), (('report',), F['report_en']), (('es', 'problema'), F['report_es'])]:
    d = os.path.join(here, *ruta)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(feedback(f))
print('ok')
